"""Histogram of benchmark half-trip durations, clipped at 95th percentile.

Usage: python -m afor_benchmarks.plot_hist
"""

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
})

RESULTS_FILE = Path(__file__).parent.parent / "results.json"


def main():
    with open(RESULTS_FILE) as f:
        results = json.load(f)

    entries = []
    for name, bench in results.items():
        stamps = np.asarray(bench["stamps_ns"], dtype=np.int64)
        periods_us = np.diff(stamps) / 1_000.0
        entries.append((np.median(periods_us), name, bench))
    entries.sort(reverse=True)

    n_benchmarks = len(entries)
    fig, axes = plt.subplots(n_benchmarks, 1, figsize=(10, 3.5 * n_benchmarks))
    if n_benchmarks == 1:
        axes = [axes]

    for ax, (_, name, bench) in zip(axes, entries):
        stamps = np.asarray(bench["stamps_ns"], dtype=np.int64)
        periods_us = np.diff(stamps) / 1_000.0  # ns -> us

        p99 = np.percentile(periods_us, 99)
        clipped = periods_us[periods_us <= p99]

        ax.hist(clipped, bins=100, edgecolor="black", linewidth=0.3)
        ax.set_title(f"{name}  (max = {periods_us.max():.1f} us)")
        ax.set_xlabel("Half-trip duration (us)")
        ax.set_ylabel("Count")
        ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    out = RESULTS_FILE.parent / "histogram.svg"
    plt.savefig(out, dpi=150)
    print(f"Saved {out}")


if __name__ == "__main__":
    main()
