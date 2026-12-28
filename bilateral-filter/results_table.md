Sequential baseline: 0.6402 s (2048x2048, radius 5, 10 cores)

| Method | Threads | Time (s) | Speedup | Efficiency | Max diff vs sequential |
|---|---|---|---|---|---|
| std::thread static | 1 | 0.6368 | 1.01x | 101% | 0 |
| std::thread static | 2 | 0.3322 | 1.93x | 96% | 0 |
| std::thread static | 4 | 0.2076 | 3.08x | 77% | 0 |
| std::thread static | 8 | 0.1614 | 3.97x | 50% | 0 |
| std::thread static | 10 | 0.1302 | 4.92x | 49% | 0 |
| std::thread dynamic | 1 | 0.6370 | 1.01x | 101% | 0 |
| std::thread dynamic | 2 | 0.3352 | 1.91x | 96% | 0 |
| std::thread dynamic | 4 | 0.1942 | 3.30x | 82% | 0 |
| std::thread dynamic | 8 | 0.1465 | 4.37x | 55% | 0 |
| std::thread dynamic | 10 | 0.1318 | 4.86x | 49% | 0 |
| Pthreads static | 1 | 0.6326 | 1.01x | 101% | 0 |
| Pthreads static | 2 | 0.3462 | 1.85x | 92% | 0 |
| Pthreads static | 4 | 0.1975 | 3.24x | 81% | 0 |
| Pthreads static | 8 | 0.1482 | 4.32x | 54% | 0 |
| Pthreads static | 10 | 0.1382 | 4.63x | 46% | 0 |
| OpenMP static | 1 | 0.6357 | 1.01x | 101% | 0 |
| OpenMP static | 2 | 0.3523 | 1.82x | 91% | 0 |
| OpenMP static | 4 | 0.2057 | 3.11x | 78% | 0 |
| OpenMP static | 8 | 0.1518 | 4.22x | 53% | 0 |
| OpenMP static | 10 | 0.1369 | 4.68x | 47% | 0 |
| OpenMP dynamic | 1 | 0.6452 | 0.99x | 99% | 0 |
| OpenMP dynamic | 2 | 0.3561 | 1.80x | 90% | 0 |
| OpenMP dynamic | 4 | 0.2016 | 3.18x | 79% | 0 |
| OpenMP dynamic | 8 | 0.1528 | 4.19x | 52% | 0 |
| OpenMP dynamic | 10 | 0.1386 | 4.62x | 46% | 0 |
