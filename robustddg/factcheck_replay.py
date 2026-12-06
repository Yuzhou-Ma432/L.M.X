"""Replay exp1 from its LLM response cache, offline, to recover the exact prompts.

`CacheOnlyLLM` computes the same cache key as `llm.OpenAICompatClient` and only
reads the cache: a miss raises `CacheMiss` (it never calls an API). Every call
is logged, so the prompts that produced each committed description can be
recovered and compared with the committed texts.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .inject_errors import OPS, inject
from .pipeline import run, semantic_for
from .profiler import profile_df


class CacheMiss(RuntimeError):
    pass


def load_corpus(corpus_dir: str | Path, max_rows: int = 2000) -> list[dict]:
    """Same as `corpus.load`, but reads meta.json as UTF-8 (the original uses the
    locale encoding, which fails on Chinese Windows)."""
    import pandas as pd
    d = Path(corpus_dir)
    out = []
    for m in json.loads((d / "meta.json").read_text(encoding="utf-8")):
        f = d / f"{m['id']}.csv"
        if f.exists():
            df = pd.read_csv(f, nrows=max_rows, low_memory=False)
            out.append({**m, "df": df[[c for c in df.columns if not str(c).startswith(":@")]]})
    return out


class CacheOnlyLLM:
    def __init__(self, cache_dir: str | Path, model: str = "deepseek-chat", temperature: float = 0.0):
        self.dir, self.model, self.temperature = Path(cache_dir), model, temperature
        self.log: list[dict] = []

    def chat(self, system: str, user: str, max_tokens: int = 400) -> str:
        key = json.dumps([self.model, self.temperature, max_tokens, system, user])  # as OpenAICompatClient._key
        path = self.dir / f"{hashlib.sha256(key.encode()).hexdigest()}.json"
        self.log.append({"system": system, "user": user, "max_tokens": max_tokens, "hit": path.exists()})
        if not path.exists():
            raise CacheMiss(f"no cached response for a {max_tokens}-token call")
        return json.loads(path.read_text(encoding="utf-8"))["content"]


def _run_logged(llm: CacheOnlyLLM, *args, **kw) -> dict:
    start = len(llm.log)
    res = run(*args, **kw)
    calls = llm.log[start:]                       # topic, ufd, sfd (in this order)
    return {"ufd": res.ufd, "sfd": res.sfd, "topic": res.topic, "flags": res.flags,
            "profile_text": res.profile_text, "semantic_text": res.semantic_text,
            "ufd_prompt": calls[1]["user"] if len(calls) > 1 else "",
            "sfd_prompt": calls[2]["user"] if len(calls) > 2 else ""}


def replay_dataset(d: dict, llm: CacheOnlyLLM) -> dict:
    """Re-run exp1's steps for one corpus dataset; returns per-op replayed runs.

    Mirrors experiments/exp1_propagation.main: one profile + semantic profile per
    dataset, then clean / clean+cc and per-op corrupt / corrupt+cc runs.
    """
    df, title = d["df"], d["title"]
    prof = profile_df(df, title)
    sem = semantic_for(llm, df)
    out = {"profile": prof,
           "clean": _run_logged(llm, df, title, llm, profile=prof, semantic=sem),
           "ops": {}}
    for op in OPS:
        inj = inject(prof, op, d["id"])
        if inj is None:
            continue
        bad_prof, rec = inj
        out["ops"][op] = {
            "injection": rec.dict(),
            "corrupt": _run_logged(llm, df, title, llm, profile=bad_prof, semantic=sem),
            "corrupt_cc": _run_logged(llm, df, title, llm, profile=bad_prof, semantic=sem,
                                      crosscheck=True),
        }
    return out
