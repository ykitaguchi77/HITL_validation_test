"""Within-study inter-rater agreement on manual trials (rater vs rater, NOT vs GT).

Images annotated manually by two study annotators (A=3 run of the A=6 rotation:
20 images) are compared pairwise per structure with the same rasterisation and
boundary code as scoring.py. Used to fix the non-inferiority margin
delta_k = 0.5 x median pairwise ASSD (analysis_plan v2.1 §6) without looking at
any proposal-condition outcome or at manual-vs-GT quality.

Run:  python scripts/analysis/inter_rater_manual.py
Writes outputs/analysis/inter_rater_manual_pairs.csv and prints per-structure stats.
"""
from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "webapp" / "backend"))
from config import CLASSES  # noqa: E402
from geometry import rasterize_class  # noqa: E402
from scoring import boundary_metrics  # noqa: E402


def load_manual(results: Path) -> dict:
    """{image_id: {annotator: record}} for non-practice, non-test manual trials (attempt 1)."""
    out: dict = {}
    for f in sorted(results.glob("*/records.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            r = json.loads(line)
            if r["annotator"] == "test" or r["is_practice"] or r["condition"] != "manual":
                continue
            if int(r.get("attempt") or 1) != 1:
                continue
            out.setdefault(r["image_id"], {})[r["annotator"]] = r
    return out


def main():
    manual = load_manual(ROOT / "outputs" / "results")
    rows = []
    for img, by_ann in sorted(manual.items()):
        for a, b in combinations(sorted(by_ann), 2):
            ra, rb = by_ann[a], by_ann[b]
            w, h = ra["native_size"]
            row = {"image_id": img, "rater_a": a, "rater_b": b, "gaze": ra["gaze"]}
            for cls in CLASSES:
                k, kind = cls["key"], cls["kind"]
                ma = rasterize_class(ra["annotation"].get(k, []), kind, h, w)
                mb = rasterize_class(rb["annotation"].get(k, []), kind, h, w)
                for m, v in boundary_metrics(ma, mb).items():
                    row[f"{k}_{m}"] = v
            rows.append(row)
    df = pd.DataFrame(rows)
    od = ROOT / "outputs" / "analysis"
    od.mkdir(parents=True, exist_ok=True)
    df.to_csv(od / "inter_rater_manual_pairs.csv", index=False)
    print(f"pairs: {len(df)}  ({df.groupby(['rater_a', 'rater_b']).size().to_dict()})")
    for cls in CLASSES:
        s = df[f"{cls['key']}_assd"].dropna()
        print(f"{cls['key']:7s} ASSD median {s.median():.2f} px  IQR {s.quantile(.25):.2f}-{s.quantile(.75):.2f}"
              f"  mean {s.mean():.2f}  -> delta = 0.5 x median = {0.5 * s.median():.2f} px")
    print(f"Wrote {od / 'inter_rater_manual_pairs.csv'}")


if __name__ == "__main__":
    main()
