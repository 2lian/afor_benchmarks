"""Box-and-whisker plot of benchmark half-trip durations.

Usage: python -m afor_benchmarks.plot_box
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

    ros_entries, other_entries = [], []
    for name, bench in results.items():
        stamps = np.asarray(bench["stamps_ns"], dtype=np.int64)
        periods_us = np.diff(stamps) / 1_000.0  # ns -> us
        p99 = np.percentile(periods_us, 99)
        periods_us = periods_us[periods_us <= p99]
        entry = (np.median(periods_us), name, periods_us)
        if "ROS 2" in name:
            ros_entries.append(entry)
        else:
            other_entries.append(entry)

    ros_entries.sort(reverse=True)
    other_entries.sort(reverse=True)
    ros_names = [e[1] for e in ros_entries]
    ros_data = [e[2] for e in ros_entries]
    other_names = [e[1] for e in other_entries]
    other_data = [e[2] for e in other_entries]

    def plot_panel(ax, data, names, title):
        n = len(data)
        positions = [i * 0.6 for i in range(n)]
        ax.violinplot(data, positions=positions, showextrema=False, widths=0.5)
        ax.boxplot(data, positions=positions, tick_labels=names,
                   showfliers=False, notch=True, autorange=True,
                   widths=0.2)
        ax.set_ylabel("Half-trip duration (us)")
        ax.set_title(title)
        ax.tick_params(axis="x", rotation=35)
        for label in ax.get_xticklabels():
            label.set_ha("right")
        ax.set_xlim(positions[0] - 0.4, positions[-1] + 0.4)
        ax.set_ylim(bottom=0)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.grid(axis="y", alpha=0.3)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 10))
    plot_panel(ax1, ros_data, ros_names, "rclpy-based: Jazzy vs Lyrical")
    plot_panel(ax2, other_data, other_names, "rclpy-free")

    plt.tight_layout()
    out = RESULTS_FILE.parent / "box_plot.pdf"
    plt.savefig(out)
    print(f"Saved {out}")
    # plt.show()


if __name__ == "__main__":
    main()
