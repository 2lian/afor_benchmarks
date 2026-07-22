# ROS

## Summary table

Print the median and standard deviation of every result in `results.json`:

```
pixi run summary
```

`run_all.bash` runs Zenoh twice on CPython 3.14t: once with the GIL that
`eclipse-zenoh` 1.9.0 enables at import time, and once with `PYTHON_GIL=0`.
The latter is labeled experimental because the extension has not declared
free-threading support. Each benchmark verifies the actual runtime GIL state
before recording its result.

PyZeros is compared on regular CPython 3.14 and on CPython 3.14t with
`PYTHON_GIL=0`. Its free-threaded run is experimental for the same reason as
the direct Zenoh benchmarks.

ROS free-threading is not included yet. RoboStack's Lyrical `rclpy` packages
are built for the regular CPython 3.14 ABI (`cp314`), not the free-threaded
ABI (`cp314t`); Jazzy packages target regular CPython 3.12. A valid ROS
free-threaded comparison therefore requires RoboStack/ROS binary packages
built for `cp314t`, not just `PYTHON_GIL=0`.

## Single Threaded Exec

### Raw

```
Bench Samples: 431_000  warmup: 1_000
Bench Time (s): 29.915

Hz (messages/sec): 14_407.51
Half trip duration (ns): 69_408.4  ±  4_111.0
--- Details ---
HDT var  (ns^2): 16_900_487.6
HDT min/med/max (ns): 60_260.0 / 68_706.0 / 398_084.0
HDT p95/p99 (ns): 73_959.0 / 84_788.0
Jitter ref HDT (ns): 69_408.4  (nominal_hz=None)
Jitter std (ns): 0.0
Jitter p50/p95/p99/max |e| (ns): 1_375.4035833029732 / 5_222.596416697021 / 15_379.616416697043 / 328_675.596416697
Jitter peak-to-peak (ns): 337_823.99999999994
Coeff. of variation (std/mean): 5.922943e-02
```

### Afor

```
Bench Samples: 228_000  warmup: 1_000
Bench Time (s): 29.814

Hz (messages/sec): 7_647.51
Half trip duration (ns): 130_762.0  ±  17_568.0
--- Details ---
HDT var  (ns^2): 308_633_065.7
HDT min/med/max (ns): 77_942.0 / 126_852.0 / 1_149_731.0
HDT p95/p99 (ns): 147_816.1 / 222_831.6
Jitter ref HDT (ns): 130_762.0  (nominal_hz=None)
Jitter std (ns): 0.0
Jitter p50/p95/p99/max |e| (ns): 5_456.036982618367 / 17_156.063017381617 / 92_069.56301738133 / 1_018_968.9630173816
Jitter peak-to-peak (ns): 1_071_789.0
Coeff. of variation (std/mean): 1.343506e-01
```

## Multi Threaded Executor

### Raw

```
Bench Samples: 319_000  warmup: 1_000
Bench Time (s): 29.873

Hz (messages/sec): 10_678.48
Half trip duration (ns): 93_646.5  ±  74_863.3
--- Details ---
HDT var  (ns^2): 5_604_513_349.8
HDT min/med/max (ns): 12_600.0 / 125_673.0 / 3_915_315.0
HDT p95/p99 (ns): 202_249.2 / 263_780.1
Jitter ref HDT (ns): 93_646.5  (nominal_hz=None)
Jitter std (ns): 0.0
Jitter p50/p95/p99/max |e| (ns): 69_299.53841861572 / 108_602.66158138422 / 170_133.52158138435 / 3_821_668.4615813843
Jitter peak-to-peak (ns): 3_902_714.9999999995
Coeff. of variation (std/mean): 7.994241e-01
```

### Afor

```
Bench Samples: 135_000  warmup: 1_000
Bench Time (s): 29.615

Hz (messages/sec): 4_558.52
Half trip duration (ns): 219_371.0  ±  46_442.7
--- Details ---
HDT var  (ns^2): 2_156_926_897.5
HDT min/med/max (ns): 91_505.0 / 207_208.0 / 841_269.0
HDT p95/p99 (ns): 313_329.3 / 375_732.0
Jitter ref HDT (ns): 219_371.0  (nominal_hz=None)
Jitter std (ns): 0.0
Jitter p50/p95/p99/max |e| (ns): 22_097.04547441094 / 107_095.14547441094 / 156_360.95452558858 / 621_897.954525589
Jitter peak-to-peak (ns): 749_764.0
Coeff. of variation (std/mean): 2.117086e-01
```

## Zenoh (no gil)

### Raw

```
Bench Samples: 11_920_000  warmup: 1_000
Bench Time (s): 29.989

Hz (messages/sec): 397_481.29
Half trip duration (ns): 2_515.8  ±  17_448.3
--- Details ---
HDT var  (ns^2): 304_442_657.1
HDT min/med/max (ns): 1_123.0 / 2_359.0 / 26_805_917.0
HDT p95/p99 (ns): 3_195.0 / 4_619.0
Jitter ref HDT (ns): 2_515.8  (nominal_hz=None)
Jitter std (ns): 0.0
Jitter p50/p95/p99/max |e| (ns): 195.84188824176925 / 680.1581117582309 / 2_103.158111758231 / 26_803_401.15811176
Jitter peak-to-peak (ns): 26_804_794.0
Coeff. of variation (std/mean): 6.935366e+00
```

### Afor

```
Bench Samples: 4_067_000  warmup: 1_000
Bench Time (s): 29.982

Hz (messages/sec): 135_649.42
Half trip duration (ns): 7_371.9  ±  9_809.2
--- Details ---
HDT var  (ns^2): 96_220_913.2
HDT min/med/max (ns): 6_102.0 / 7_038.0 / 9_748_800.0
HDT p95/p99 (ns): 8_687.0 / 11_220.0
Jitter ref HDT (ns): 7_371.9  (nominal_hz=None)
Jitter std (ns): 0.0
Jitter p50/p95/p99/max |e| (ns): 415.9466097729545 / 1_315.0533902270456 / 3_848.053390227045 / 9_741_428.053390227
Jitter peak-to-peak (ns): 9_742_698.000000002
Coeff. of variation (std/mean): 1.330615e+00
```

### Afor (with gil)

```
Bench Samples: 3_856_000  warmup: 1_000
Bench Time (s): 29.986

Hz (messages/sec): 128_595.11
Half trip duration (ns): 7_776.3  ±  9_070.6
--- Details ---
HDT var  (ns^2): 82_276_495.9
HDT min/med/max (ns): 6_184.0 / 7_336.0 / 8_093_081.0
HDT p95/p99 (ns): 9_629.0 / 12_095.0
Jitter ref HDT (ns): 7_776.3  (nominal_hz=None)
Jitter std (ns): 0.0
Jitter p50/p95/p99/max |e| (ns): 576.3476707333182 / 1_852.6523292666827 / 4_318.6523292666825 / 8_085_304.652329267
Jitter peak-to-peak (ns): 8_086_897.000000001
Coeff. of variation (std/mean): 1.166440e+00
```

# Native

```
Bench Samples: 13_648_000  warmup: 1_000
Bench Time (s): 29.995

Hz (messages/sec): 455_015.66
Half trip duration (ns): 2_197.7  ±  18_188.7
--- Details ---
HDT var  (ns^2): 330_827_623.3
HDT min/med/max (ns): 1_850.0 / 2_148.0 / 28_138_488.0
HDT p95/p99 (ns): 2_273.0 / 3_155.0
Jitter ref HDT (ns): 2_197.7  (nominal_hz=None)
Jitter std (ns): 0.0
Jitter p50/p95/p99/max |e| (ns): 57.72670396590754 / 158.72670396590752 / 957.2732960340925 / 28_136_290.273296032
Jitter peak-to-peak (ns): 28_136_638.0
Coeff. of variation (std/mean): 8.276128e+00
```

# PyZeROS

## Cydr serde

```
Bench Samples: 2_364_000  warmup: 1_000
Bench Time (s): 29.979

Hz (messages/sec): 78_855.13
Half trip duration (ns): 12_681.5  ±  2_979.8
--- Details ---
HDT var  (ns^2): 8_879_112.2
HDT min/med/max (ns): 10_416.0 / 12_364.0 / 473_770.0
HDT p95/p99 (ns): 14_794.0 / 16_872.0
Jitter ref HDT (ns): 12_681.5  (nominal_hz=None)
Jitter std (ns): 0.0
Jitter p50/p95/p99/max |e| (ns): 496.48867871771563 / 2_113.511321282285 / 4_190.511321282285 / 461_088.51132128225
Jitter peak-to-peak (ns): 463_353.99999999994
Coeff. of variation (std/mean): 2.349711e-01
```

## Cyclone serde

```
Bench Samples: 1_472_000  warmup: 1_000
Bench Time (s): 29.966

Hz (messages/sec): 49_123.08
Half trip duration (ns): 20_357.0  ±  4_274.0
--- Details ---
HDT var  (ns^2): 18_267_108.4
HDT min/med/max (ns): 15_954.0 / 19_907.0 / 1_290_750.0
HDT p95/p99 (ns): 22_948.0 / 26_561.0
Jitter ref HDT (ns): 20_357.0  (nominal_hz=None)
Jitter std (ns): 0.0
Jitter p50/p95/p99/max |e| (ns): 1_069.9569266011738 / 2_921.956926601172 / 6_203.956926601172 / 1_270_392.9569266012
Jitter peak-to-peak (ns): 1_274_796.0
Coeff. of variation (std/mean): 2.099521e-01
```
