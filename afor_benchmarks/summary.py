"""Print median and standard deviation for every benchmark in ``results.json``.

Usage:
    pixi run python -m afor_benchmarks.summary
    pixi run python -m afor_benchmarks.summary path/to/results.json
"""

import argparse
import json
from pathlib import Path
from statistics import median, stdev


DEFAULT_RESULTS_FILE = Path(__file__).parent.parent / "results.json"


def stats(benchmark: dict) -> tuple[float, float]:
    """Return median period and sample standard deviation in nanoseconds."""
    # These fields are written by base.MyNode and avoid reprocessing timestamps.
    if "med_ns" in benchmark and "std_ns" in benchmark:
        return float(benchmark["med_ns"]), float(benchmark["std_ns"])

    # Keep the script useful for result files containing only raw timestamps.
    periods_ns = [
        right - left
        for left, right in zip(benchmark["stamps_ns"], benchmark["stamps_ns"][1:])
    ]
    if not periods_ns:
        raise ValueError("benchmark has no timestamp intervals")
    return float(median(periods_ns)), float(stdev(periods_ns)) if len(periods_ns) > 1 else 0.0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "results_file",
        nargs="?",
        type=Path,
        default=DEFAULT_RESULTS_FILE,
        help=f"JSON results file (default: {DEFAULT_RESULTS_FILE})",
    )
    args = parser.parse_args()

    with args.results_file.open() as file:
        results = json.load(file)

    rows = []
    for name, benchmark in results.items():
        med_ns, std_ns = stats(benchmark)
        rows.append((" ".join(name.split()), med_ns, std_ns))
    rows.sort(key=lambda row: row[1], reverse=True)

    name_width = max([len("benchmark"), *(len(row[0]) for row in rows)])
    print(f"{'benchmark':<{name_width}}  {'median (ns)':>14}  {'std dev (ns)':>16}")
    print(f"{'-' * name_width}  {'-' * 14}  {'-' * 16}")
    for name, med_ns, std_ns in rows:
        print(f"{name:<{name_width}}  {med_ns:>14,.1f}  {std_ns:>16,.1f}")


if __name__ == "__main__":
    main()
