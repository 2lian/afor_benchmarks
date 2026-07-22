import json
import os
import sys
import sysconfig
import time
from colorama import Fore
from abc import ABC, abstractmethod
from pathlib import Path

import numpy as np

BENCH_TIME = 10
BENCH_TIME = int(BENCH_TIME * 1e9)

RESULTS_FILE = Path(__file__).parent.parent / "results.json"


def gil_label() -> str:
    """Describe and, when requested, verify this process's GIL state."""
    free_threaded_build = bool(sysconfig.get_config_var("Py_GIL_DISABLED"))
    gil_enabled = getattr(sys, "_is_gil_enabled", lambda: True)()

    expected = os.environ.get("AFOR_EXPECT_GIL")
    if expected is not None and gil_enabled != (expected == "1"):
        raise RuntimeError(
            f"Expected GIL enabled={expected == '1'}, got {gil_enabled}. "
            "The benchmark result would be mislabeled."
        )

    if not free_threaded_build:
        return "GIL"
    if gil_enabled:
        return "GIL (enabled by extension)"
    return "no GIL (forced, experimental)"


def save_result(name: str, data: dict):
    """Merge one benchmark result into the shared results.json."""
    if os.environ.get("AFOR_EXPECT_GIL") is not None:
        gil_label()
    if RESULTS_FILE.exists():
        with open(RESULTS_FILE) as f:
            all_results = json.load(f)
    else:
        all_results = {}
    all_results[name] = data
    with open(RESULTS_FILE, "w") as f:
        json.dump(all_results, f, indent=2)


class MyNode(ABC):
    def __init__(self):
        self.stamps = []
        self.count = 0
        self.result_data = {}

    @abstractmethod
    def world_send(self): ...

    @abstractmethod
    def hello_send(self): ...

    @abstractmethod
    def finish(self): ...

    @abstractmethod
    def run(self, *args, **kwargs): ...

    def results(self, warmup: int = 1000, nominal_hz: float | None = None) -> dict:

        stamps = np.asarray(self.stamps[warmup:-warmup], dtype=np.int64)
        if stamps.size < warmup * 2:
            print(f"Not enough stamps after warmup={warmup}: n={stamps.size}")
            return {}

        # Total duration (s)
        total_s = (stamps[-1] - stamps[0]) / 1e9

        # Inter-arrival / period sequence (s)
        periods_s = np.diff(stamps) / 1e9  # length = n-1

        mean_T = periods_s.mean()
        std_T = periods_s.std(ddof=1) if periods_s.size > 1 else 0.0
        var_T = (periods_s * 1e9).var(ddof=1) if periods_s.size > 1 else 0.0

        # Choose reference period for jitter
        ref_T = (1.0 / nominal_hz) if (nominal_hz is not None) else mean_T
        jitter_s = periods_s - ref_T
        jitter_abs_s = np.abs(jitter_s)

        # Frequency estimates
        hz_from_total_events = stamps.size / total_s  # matches your original intent
        hz_from_intervals = (stamps.size - 1) / total_s  # interval-consistent

        # Percentiles for periods and absolute jitter
        p = np.percentile(periods_s, [0, 1, 5, 50, 95, 99, 100])
        ja = np.percentile(jitter_abs_s, [50, 95, 99, 100])

        print()
        print(f"Bench Samples: {stamps.size:_}  warmup: {warmup:_}")
        print(f"Bench Time (s): {total_s:_.3f}")
        print()
        print(f"Hz (messages/sec): {hz_from_total_events:_.2f}")
        print(f"Half trip duration (ns): {Fore.CYAN}{mean_T*1e9:_.1f}{Fore.RESET}  ±  {std_T*1e9:_.1f}")
        print("--- Details ---")
        print(f"HDT var  (ns^2): {var_T:_.1f}")
        print(
            f"HDT min/med/max (ns): {p[0]*1e9:_.1f} / {p[3]*1e9:_.1f} / {p[6]*1e9:_.1f}"
        )
        print(f"HDT p95/p99 (ns): {p[4]*1e9:_.1f} / {p[5]*1e9:_.1f}")

        print(f"Jitter ref HDT (ns): {ref_T*1e9:_.1f}  (nominal_hz={nominal_hz})")
        print(
            f"Jitter std (ns): {jitter_s.std(ddof=1) if jitter_s.size > 1 else 0.0*1e9:_.1f}"
        )
        print(
            f"Jitter p50/p95/p99/max |e| (ns): {ja[0]*1e9:_} / {ja[1]*1e9:_} / {ja[2]*1e9:_} / {ja[3]*1e9:_}"
        )
        print(f"Jitter peak-to-peak (ns): {(periods_s.max() - periods_s.min())*1e9:_}")
        print(
            f"Coeff. of variation (std/mean): {(std_T / mean_T) if mean_T > 0 else np.nan:.6e}"
        )

        self.result_data = {
            "stamps_ns": stamps.tolist(),
            "bench_samples": int(stamps.size),
            "bench_time_s": float(total_s),
            "hz": float(hz_from_total_events),
            "mean_ns": float(mean_T * 1e9),
            "std_ns": float(std_T * 1e9),
            "var_ns2": float(var_T),
            "min_ns": float(p[0] * 1e9),
            "p01_ns": float(p[1] * 1e9),
            "p05_ns": float(p[2] * 1e9),
            "med_ns": float(p[3] * 1e9),
            "p95_ns": float(p[4] * 1e9),
            "p99_ns": float(p[5] * 1e9),
            "max_ns": float(p[6] * 1e9),
            "jitter_std_ns": float(jitter_s.std(ddof=1) * 1e9 if jitter_s.size > 1 else 0.0),
            "jitter_p2p_ns": float((periods_s.max() - periods_s.min()) * 1e9),
            "cv": float((std_T / mean_T) if mean_T > 0 else np.nan),
        }
        return self.result_data

    def world_cbk(self, msg):
        # print("w")
        the_end = self.cbk()
        if not the_end:
            self.hello_send()

    def hello_cbk(self, msg):
        # print("h")
        the_end = self.cbk()
        if not the_end:
            self.world_send()

    def cbk(self):
        # print(self.count)
        self.count += 1
        now = time.perf_counter_ns()
        self.stamps.append(now)
        if self.count % 1000 ==0:
            if now - self.stamps[100] > BENCH_TIME:
                self.results()
                self.finish()
                return True
        return False
