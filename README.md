# ROS

## Single Threaded Exec

### Raw

```
n_stamps: 99996  n_intervals: 99995  warmup: 5
Time (s): 7.035199652
Hz (events/time): 14213.669113   Hz (intervals/time): 14213.526971
Period mean (s): 7.035551430e-05
Period std  (s): 4.368965854e-06
Period var  (s^2): 1.908786264e-11
Period min/med/max (s): 6.500000000e-05 / 6.946700000e-05 / 3.981420000e-04
Period p95/p99 (s): 7.607300000e-05 / 8.416424000e-05
Jitter ref period (s): 7.035551430e-05  (nominal_hz=None)
Jitter std (s): 4.368965854e-06
Jitter p50/p95/p99/max |e| (s): 1.349514296e-06 / 5.717485704e-06 / 1.380872570e-05 / 3.277864857e-04
Jitter peak-to-peak (s): 3.331420000e-04
Coeff. of variation (std/mean): 6.209841e-02
MultiThreadedExecutor
```

### Afor

```
n_stamps: 99996  n_intervals: 99995  warmup: 5
Time (s): 13.646317555
Hz (events/time): 7327.691122   Hz (intervals/time): 7327.617842
Period mean (s): 1.364699990e-04
Period std  (s): 1.622168981e-05
Period var  (s^2): 2.631432204e-10
Period min/med/max (s): 7.713500000e-05 / 1.333610000e-04 / 1.038393000e-03
Period p95/p99 (s): 1.563260000e-04 / 2.013375800e-04
Jitter ref period (s): 1.364699990e-04  (nominal_hz=None)
Jitter std (s): 1.622168981e-05
Jitter p50/p95/p99/max |e| (s): 4.474999050e-06 / 2.005200095e-05 / 6.486758095e-05 / 9.019230010e-04
Jitter peak-to-peak (s): 9.612580000e-04
Coeff. of variation (std/mean): 1.188663e-01
```

## Multi Threaded Executor

### Raw

```
n_stamps: 99996  n_intervals: 99995  warmup: 5
Time (s): 12.526025611
Hz (events/time): 7983.058881   Hz (intervals/time): 7982.979047
Period mean (s): 1.252665194e-04
Period std  (s): 1.266163370e-05
Period var  (s^2): 1.603169681e-10
Period min/med/max (s): 7.600800000e-05 / 1.231770000e-04 / 1.265957000e-03
Period p95/p99 (s): 1.402186000e-04 / 1.590253000e-04
Jitter ref period (s): 1.252665194e-04  (nominal_hz=None)
Jitter std (s): 1.266163370e-05
Jitter p50/p95/p99/max |e| (s): 3.670519436e-06 / 1.543380777e-05 / 3.666456290e-05 / 1.140690481e-03
Jitter peak-to-peak (s): 1.189949000e-03
Coeff. of variation (std/mean): 1.010776e-01
```

### Afor

```
n_stamps: 99996  n_intervals: 99995  warmup: 5
Time (s): 21.753155935
Hz (events/time): 4596.850236   Hz (intervals/time): 4596.804266
Period mean (s): 2.175424365e-04
Period std  (s): 4.277669090e-05
Period var  (s^2): 1.829845285e-09
Period min/med/max (s): 9.528900000e-05 / 2.061990000e-04 / 1.156055000e-03
Period p95/p99 (s): 3.085166000e-04 / 3.679567800e-04
Jitter ref period (s): 2.175424365e-04  (nominal_hz=None)
Jitter std (s): 4.277669090e-05
Jitter p50/p95/p99/max |e| (s): 1.826343647e-05 / 1.013194746e-04 / 1.504143435e-04 / 9.385125635e-04
Jitter peak-to-peak (s): 1.060766000e-03
Coeff. of variation (std/mean): 1.966361e-01
```

## Zenoh

### Raw

```
n_stamps: 98001  n_intervals: 98000  warmup: 1000
Time (s): 0.288994810
Hz (events/time): 339109.896126   Hz (intervals/time): 339106.435856
Period mean (s): 2.948926633e-06
Period std  (s): 2.152704458e-06
Period var  (s^2): 4.634136482e-12
Period min/med/max (s): 1.443000000e-06 / 2.651000000e-06 / 1.827070000e-04
Period p95/p99 (s): 5.148000000e-06 / 8.522010000e-06
Jitter ref period (s): 2.948926633e-06  (nominal_hz=None)
Jitter std (s): 2.152704458e-06
Jitter p50/p95/p99/max |e| (s): 3.309266327e-07 / 2.199073367e-06 / 5.573083367e-06 / 1.797580734e-04
Jitter peak-to-peak (s): 1.812640000e-04
Coeff. of variation (std/mean): 7.299959e-01
```

### Afor

```
n_stamps: 99996  n_intervals: 99995  warmup: 5
Time (s): 1.053806846
Hz (events/time): 94890.254680   Hz (intervals/time): 94889.305739
Period mean (s): 1.053859539e-05
Period std  (s): 4.033499621e-06
Period var  (s^2): 1.626911919e-11
Period min/med/max (s): 7.682000000e-06 / 1.055500000e-05 / 3.260950000e-04
Period p95/p99 (s): 1.231000000e-05 / 1.418718000e-05
Jitter ref period (s): 1.053859539e-05  (nominal_hz=None)
Jitter std (s): 4.033499621e-06
Jitter p50/p95/p99/max |e| (s): 1.134404610e-06 / 2.035404610e-06 / 3.648584610e-06 / 3.155564046e-04
Jitter peak-to-peak (s): 3.184130000e-04
Coeff. of variation (std/mean): 3.827360e-01
```

### Afor No GIL

```
n_stamps: 99996  n_intervals: 99995  warmup: 5
Time (s): 0.917433698
Hz (events/time): 108995.342353   Hz (intervals/time): 108994.252356
Period mean (s): 9.174795720e-06
Period std  (s): 4.869909708e-06
Period var  (s^2): 2.371602057e-11
Period min/med/max (s): 6.525000000e-06 / 8.739000000e-06 / 4.254350000e-04
Period p95/p99 (s): 1.173100000e-05 / 1.301018000e-05
Jitter ref period (s): 9.174795720e-06  (nominal_hz=None)
Jitter std (s): 4.869909708e-06
Jitter p50/p95/p99/max |e| (s): 6.597957198e-07 / 2.556204280e-06 / 3.835384280e-06 / 4.162602043e-04
Jitter peak-to-peak (s): 4.189100000e-04
Coeff. of variation (std/mean): 5.307922e-01
```

# Native

```
n_stamps: 99996  n_intervals: 99995  warmup: 5
Time (s): 0.365533146
Hz (events/time): 273562.058856   Hz (intervals/time): 273559.323126
Period mean (s): 3.655514236e-06
Period std  (s): 1.540769261e-06
Period var  (s^2): 2.373969916e-12
Period min/med/max (s): 3.042000000e-06 / 3.566000000e-06 / 2.448080000e-04
Period p95/p99 (s): 3.838000000e-06 / 6.083000000e-06
Jitter ref period (s): 3.655514236e-06  (nominal_hz=None)
Jitter std (s): 1.540769261e-06
Jitter p50/p95/p99/max |e| (s): 1.105142357e-07 / 4.585142357e-07 / 2.427485764e-06 / 2.411524858e-04
Jitter peak-to-peak (s): 2.417660000e-04
Coeff. of variation (std/mean): 4.214918e-01
```
