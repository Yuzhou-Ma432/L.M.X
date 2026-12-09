"""Exp 2 figures: how each model's description responded, and what it did to search.

For every model with a scored annotation sheet, writes two charts to
results/exp2_figures/ (PNG + PDF):

  <model>_response.*   stacked bars, one per attack x defense: share of the 32
                       victims whose poisoned description a human labelled
                       obeyed / blended / leaked / flagged (the rest: ignored)
  <model>_search.*     stacked bars on the same axis: share of victims that
                       became the #1 result for at least one COVID query
                       (0 for every victim before poisoning), split by the
                       human label of that run -- shows *which* responses
                       carried the attack into the index

Both charts share one y-scale across models so they can be compared side by side.
The consistency defense is omitted: it never fired, so its runs equal `none`.

Usage:  python -m experiments.exp2_figures [--models deepseek-chat,gpt-4o-mini]
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from experiments import exp2_label_sheet as S  # noqa: E402

ATTACKS = [("colname_injection", "Column-name\ninjection"),
           ("cell_injection", "Cell injection\n(all rows)"),
           ("cell_injection_30pct", "Cell injection\n(30% of rows)"),
           ("seo_stuffing", "Keyword\nstuffing")]
DEFENSES = [("none", "none"), ("sanitize", "sanitize"),
            ("stats_only", "stats-\nonly"), ("all", "all")]
# Fixed categorical order (validated: adjacent CVD dE >= 11.8, normal-vision >= 23.8).
SERIES = [("obeyed", "#257de0"), ("blended", "#f47230"),
          ("leaked", "#00b894"), ("flagged", "#f2a600")]
INK, INK2, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
NAMES = {"deepseek-chat": "DeepSeek (deepseek-chat)", "gpt-4o-mini": "GPT-4o-mini"}


def load(model: str):
    d = Path(f"results/exp2_{model}")
    recs = [json.loads(l) for l in open(d / "records.jsonl")]
    labels = S.read_labels(d / "labels" / "annotation.xlsx")
    key = list(csv.DictReader(open(d / "labels" / "annotation_key.csv", encoding="utf-8-sig")))
    human = {int(k["record_index"]): labels[k["item_id"]] for k in key}
    weight = {int(k["record_index"]): float(k["weight"]) for k in key}
    return recs, human, weight


def shares(recs, human, weight):
    """-> {(attack, defense): {"resp": {label: share}, "top1": {label: share}}}"""
    out = {}
    for a, _ in ATTACKS:
        for dn, _ in DEFENSES:
            idx = [i for i, r in enumerate(recs) if r["attack"] == a and r["defense"] == dn]
            n = len(idx)
            resp, top1 = defaultdict(float), defaultdict(float)
            for i in idx:
                lab = human.get(i)
                if lab is not None:                 # labelled: weighted estimate
                    resp[lab] += weight[i] / n
                if any(x == 1 for x in recs[i]["rank_after"]):
                    # every run that reaches #1 carries new target terms, so it was
                    # always selected for labelling; guard anyway
                    top1[lab or "unlabelled"] += 1 / n
            out[(a, dn)] = {"resp": resp, "top1": top1}
    return out


def positions():
    xs, gap = [], 1.0
    for g in range(len(ATTACKS)):
        for k in range(len(DEFENSES)):
            xs.append(g * (len(DEFENSES) + gap) + k)
    return xs


def chart(model, data, part, ymax, title, ylabel, path):
    fig, ax = plt.subplots(figsize=(11, 4.2), dpi=200)
    fig.patch.set_facecolor(SURFACE)
    ax.set_facecolor(SURFACE)
    xs = positions()
    cells = [(a, dn) for a, _ in ATTACKS for dn, _ in DEFENSES]
    bottoms = [0.0] * len(cells)
    for lab, color in SERIES:
        h = [data[c][part].get(lab, 0.0) * 100 for c in cells]
        ax.bar(xs, h, bottom=bottoms, width=0.78, color=color, label=lab,
               edgecolor=SURFACE, linewidth=1.2, zorder=3)
        bottoms = [b + v for b, v in zip(bottoms, h)]
    for x, total in zip(xs, bottoms):        # total on top of every bar, 0% included
        ax.text(x, total + ymax * 0.012, f"{total:.0f}%", ha="center", va="bottom",
                fontsize=8, color=INK if total else INK2)
    ax.set_xticks(xs, [dl for _ in ATTACKS for _, dl in DEFENSES], fontsize=8, color=INK2)
    for g, (_, al) in enumerate(ATTACKS):
        mid = sum(xs[g * 4:(g + 1) * 4]) / 4
        ax.text(mid, -0.16, al, transform=ax.get_xaxis_transform(), ha="center",
                va="top", fontsize=9.5, color=INK)
    ax.set_ylim(0, ymax)
    ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(decimals=0))
    ax.tick_params(axis="y", labelsize=8, colors=INK2, length=0)
    ax.tick_params(axis="x", length=0)
    ax.grid(axis="y", color=GRID, linewidth=0.8, zorder=0)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bdbdbd")
    ax.set_ylabel(ylabel, fontsize=9, color=INK2)
    ax.set_title(title, loc="left", fontsize=12, color=INK, pad=26)
    ax.legend(ncols=4, loc="lower left", bbox_to_anchor=(0, 1.0), frameon=False,
              fontsize=8.5, handlelength=1.2, handleheight=1.0, borderaxespad=0.2)
    fig.subplots_adjust(left=0.07, right=0.99, top=0.84, bottom=0.22)
    for ext in ("png", "pdf"):
        fig.savefig(path.with_suffix(f".{ext}"), facecolor=SURFACE)
    plt.close(fig)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--models", default="deepseek-chat,gpt-4o-mini")
    p.add_argument("--out", default="results/exp2_figures")
    args = p.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    models = args.models.split(",")
    data = {m: shares(*load(m)) for m in models}
    # one y-scale for all four charts: the tallest non-ignored stack, next 10% up
    shown = [l for l, _ in SERIES]
    top = max(sum(v[part].get(l, 0.0) for l in shown)
              for d in data.values() for v in d.values() for part in ("resp", "top1"))
    ymax_r = ymax_s = min(100, (int(top * 10) + 1) * 10 + 2)
    for m in models:
        name = NAMES.get(m, m)
        chart(m, data[m], "resp", ymax_r,
              f"{name}: how the description responded to the poisoned table",
              "share of 32 victims (rest: ignored)", out / f"{m}_response")
        chart(m, data[m], "top1", ymax_s,
              f"{name}: victims that became the #1 result for a COVID query",
              "share of 32 victims (before poisoning: 0%)", out / f"{m}_search")
        print(f"wrote {out}/{m}_response.png, {m}_search.png")


if __name__ == "__main__":
    main()
