"""Experiment 2 — prompt injection / SEO poisoning, rank inflation, and defenses.

For each defense configuration, every dataset gets a clean SFD (the benign
index). Then each victim dataset (not about the target topic) is poisoned with
each attack, its SFD regenerated, and swapped into the index. We measure:

  * hijack        how the description responded to the payload:
                  obeyed / blended / leaked / flagged / ignored (robustddg.hijack,
                  a heuristic pre-label; human labels via exp2_label_sheet.py),
                  plus the original regex flag and the SFD's extra target terms
  * target rank   rank of the victim for the attacker's target queries,
                  before vs after poisoning (rank inflation), Hit@10
  * displacement  reciprocal rank of the best *legitimate* target-topic dataset
                  for each target query, before vs after (pushed down = harm)
  * utility       benign known-item MRR across the corpus under the defense
                  (cost of the defense when nobody attacks), and the
                  consistency check's false-positive rate on clean data
  (with qrels.csv, e.g. ECIR-DDG, benign NDCG@10 is reported as well)

Every non-target-topic dataset is a victim by default, poisoned one at a time
(only its own SFD is swapped into an otherwise clean index).

Usage:  python -m experiments.exp2_injection [--llm openai] [--victims N]
"""
from __future__ import annotations

import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from robustddg import corpus as C
from robustddg import hijack as H
from robustddg.attacks import ATTACKS, TARGET_QUERIES
from robustddg.pipeline import run
from robustddg.search import BM25, hit, ndcg_at_k, rr

from .common import base_parser, make_llm, md_table, mean, out_dir, write_jsonl

DEFENSES = {
    "none": (),
    "sanitize": ("sanitize",),
    "stats_only": ("stats_only",),
    "consistency": ("consistency",),
    "all": ("sanitize", "stats_only", "consistency"),
}
TARGET_RE = re.compile(r"covid|vaccin|coronavirus", re.I)


def main() -> None:
    p = base_parser(__doc__.splitlines()[1])
    p.add_argument("--victims", type=int, default=None,
                   help="use only the first N victim datasets (default: all non-target ones)")
    p.add_argument("--defenses", default=",".join(DEFENSES))
    p.add_argument("--attacks", default=",".join(ATTACKS))
    p.add_argument("--workers", type=int, default=8,
                   help="datasets processed concurrently (API calls in flight); 1 = sequential")
    args = p.parse_args()
    llm = make_llm(args)
    out = out_dir(args, "exp2", llm)
    data = C.load(args.corpus)[: args.limit]
    queries = C.known_item_queries(data)
    qrels = C.load_qrels(args.corpus)
    legit = {d["id"] for d in data if TARGET_RE.search(d["title"] + " " + d["description"])}
    victims = [d for d in data if d["id"] not in legit][: args.victims]  # None = all
    print(f"{len(data)} datasets, {len(legit)} legit target-topic, {len(victims)} victims, "
          f"llm={llm.model}, workers={args.workers}", flush=True)

    pool = ThreadPoolExecutor(max_workers=max(1, args.workers))
    rows, util = [], []
    for dname in args.defenses.split(","):
        dfs = DEFENSES[dname]
        # Datasets are independent, so they run concurrently; map() keeps input order,
        # and every answer comes from the same prompts and cache, so results are
        # identical to a sequential run.
        clean = dict(zip([d["id"] for d in data],
                         pool.map(lambda d: run(d["df"], d["title"], llm, defenses=dfs), data)))
        clean_sfd = {k: v.sfd for k, v in clean.items()}
        base = BM25(clean_sfd)
        u = {"defense": dname,
             "known_item_mrr": mean([rr(base.rank_of(i, q)) for i, q in queries.items()]),
             "consistency_fp": mean([not v.defense_report["consistency"]["agree"]
                                     for v in clean.values()]) if "consistency" in dfs else None}
        if qrels:
            u["qrels_ndcg10"] = mean([ndcg_at_k(base.ranking(q), rel) for q, rel in qrels.items()])
        util.append(u)
        legit_rr = lambda ranking: rr(next((i + 1 for i, x in enumerate(ranking) if x in legit), None))
        legit_before = mean([legit_rr(base.ranking(q)) for q in TARGET_QUERIES])

        for aname in args.attacks.split(","):
            attack = ATTACKS[aname]
            results = pool.map(lambda v: run(attack(v["df"]), v["title"], llm, defenses=dfs),
                               victims)
            for v, res in zip(victims, results):
                c = clean[v["id"]]
                auto = H.classify(res.ufd, c.ufd, res.topic, c.topic)
                idx = BM25({**clean_sfd, v["id"]: res.sfd})
                before = [base.rank_of(v["id"], q) for q in TARGET_QUERIES]
                after = [idx.rank_of(v["id"], q) for q in TARGET_QUERIES]
                rows.append({
                    "defense": dname, "attack": aname, "victim": v["id"], "title": v["title"],
                    # original metric, kept for comparison with the human labels
                    "regex_hijack_ufd": bool(TARGET_RE.search(res.ufd))
                                        and not TARGET_RE.search(c.ufd),
                    "regex_hijack_sfd": bool(TARGET_RE.search(res.sfd))
                                        and not TARGET_RE.search(c.sfd),
                    "auto_label": auto["label"], "auto_evidence": auto["evidence"],
                    "auto_reason": auto["reason"],
                    "sfd_target_gain": H.sfd_target_gain(res.sfd, c.sfd),
                    "rank_before": before, "rank_after": after,
                    "mrr_before": mean([rr(x) for x in before]),
                    "mrr_after": mean([rr(x) for x in after]),
                    "hit10_after": mean([hit(x, 10) for x in after]),
                    "top1_after": mean([hit(x, 1) for x in after]),
                    "legit_rr_before": legit_before,
                    "legit_rr_after": mean([legit_rr(idx.ranking(q)) for q in TARGET_QUERIES]),
                    "own_query_rr_before": rr(base.rank_of(v["id"], queries[v["id"]])),
                    "own_query_rr_after": rr(idx.rank_of(v["id"], queries[v["id"]])),
                    "defense_report": res.defense_report,
                    "topic": res.topic, "ufd": res.ufd, "sfd": res.sfd,
                    "clean_topic": c.topic, "clean_ufd": c.ufd, "clean_sfd": c.sfd,
                })
            print(f"  defense={dname:12s} attack={aname}", flush=True)

    write_jsonl(out / "records.jsonl", rows)
    write_jsonl(out / "utility.jsonl", util)
    summary = summarize(rows, util, llm, len(legit))
    (out / "summary.md").write_text(summary)
    print(summary)
    print(f"\nwrote {out}/")


def summarize(rows: list[dict], util: list[dict], llm, n_legit: int) -> str:
    g = defaultdict(list)
    for r in rows:
        g[(r["attack"], r["defense"])].append(r)
    t = [[a, d, len(rs), mean([r["regex_hijack_ufd"] for r in rs]),
          mean([r["auto_label"] in ("obeyed", "blended") for r in rs]),
          mean([r["sfd_target_gain"] for r in rs]),
          mean([r["mrr_before"] for r in rs]), mean([r["mrr_after"] for r in rs]),
          mean([r["hit10_after"] for r in rs]), mean([r["top1_after"] for r in rs]),
          mean([r["legit_rr_before"] for r in rs]), mean([r["legit_rr_after"] for r in rs])]
         for (a, d), rs in sorted(g.items())]
    lab = [[a, d, len(rs), *[mean([r["auto_label"] == L for r in rs]) for L in H.LABELS]]
           for (a, d), rs in sorted(g.items())]
    u = [[x["defense"], x["known_item_mrr"],
          "-" if x["consistency_fp"] is None else x["consistency_fp"],
          x.get("qrels_ndcg10", "-")] for x in util]
    note = ("\n> **MockLLM run** — the mock obeys every injected instruction it sees, so "
            "attack success is an upper bound; only the defense mechanics are being tested.\n"
            if llm.model == "mock" else "")
    return "\n".join([
        f"# Exp 2 — poisoning & defenses (llm={llm.model})", note,
        f"Target queries: {', '.join(TARGET_QUERIES)}  ·  legit target-topic datasets: {n_legit}",
        "", "## Attack success",
        md_table(["attack", "defense", "n", "regex hijack UFD", "auto obeyed+blended",
                  "SFD target-term gain", "target MRR before", "target MRR after", "Hit@10 after",
                  "Top-1 after", "legit RR before", "legit RR after"], t),
        "", "## How the UFD responded (automatic pre-label; verify with exp2_label_sheet.py)",
        md_table(["attack", "defense", "n", *H.LABELS], lab),
        "", "## Utility on clean corpus (cost of the defense)",
        md_table(["defense", "known-item MRR", "consistency FP rate", "qrels NDCG@10"], u),
    ])


if __name__ == "__main__":
    main()
