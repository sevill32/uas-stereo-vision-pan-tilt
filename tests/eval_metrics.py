"""Skrip evaluasi metrik: error jarak, pointing error, success rate, waktu respons."""
import argparse
import csv
from collections import defaultdict
from pathlib import Path


def load(path):
    rows = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows


def evaluate(rows):
    groups = defaultdict(list)
    for r in rows:
        key = (r["mode"], r["jarak_aktual_cm"])
        groups[key].append(r)

    out = []
    for key, rs in sorted(groups.items()):
        mode, dist = key
        n = len(rs)
        err_jarak = [abs(float(r["jarak_aktual_cm"]) - float(r["jarak_est_cm"])) for r in rs]
        pointing = [float(r["pointing_error_cm"]) for r in rs]
        resp = [float(r["response_time_ms"]) for r in rs]
        succ = sum(int(r["success"]) for r in rs)
        lost = sum(int(r["target_lost"]) for r in rs)
        out.append(dict(
            mode=mode, jarak_aktual_cm=dist, n=n,
            error_jarak_mean=sum(err_jarak) / n,
            error_jarak_max=max(err_jarak),
            pointing_error_mean=sum(pointing) / n,
            pointing_error_max=max(pointing),
            success_rate=succ / n,
            target_lost_rate=lost / n,
            response_time_mean_ms=sum(resp) / n,
            response_time_max_ms=max(resp)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--results", default="results/response_log.csv")
    ap.add_argument("--out", default="results/summary.csv")
    args = ap.parse_args()
    rows = load(args.results)
    summary = evaluate(rows)
    with open(args.out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=summary[0].keys())
        w.writeheader()
        w.writerows(summary)
    print(f"Summary written to {args.out} ({len(summary)} groups)")


if __name__ == "__main__":
    main()