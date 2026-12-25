Sequential baseline: 0.6041 s (2048x2048, radius 5, 15 cores)

| Method | Threads | Time (s) | Speedup | Efficiency | Max diff vs sequential |
|---|---|---|---|---|---|
| std::thread static | 1 | 0.6093 | 0.99x | 99% | 0 |
| std::thread static | 2 | 0.3164 | 1.91x | 95% | 0 |
| std::thread static | 4 | 0.1625 | 3.72x | 93% | 0 |
| std::thread static | 8 | 0.0961 | 6.29x | 79% | 0 |
| std::thread static | 15 | 0.0610 | 9.90x | 66% | 0 |
| std::thread dynamic | 1 | 0.6151 | 0.98x | 98% | 0 |
| std::thread dynamic | 2 | 0.3162 | 1.91x | 96% | 0 |
| std::thread dynamic | 4 | 0.1601 | 3.77x | 94% | 0 |
| std::thread dynamic | 8 | 0.0956 | 6.32x | 79% | 0 |
| std::thread dynamic | 15 | 0.0598 | 10.10x | 67% | 0 |
| OpenMP static | 1 | 0.6245 | 0.97x | 97% | 0 |
| OpenMP static | 2 | 0.3176 | 1.90x | 95% | 0 |
| OpenMP static | 4 | 0.1627 | 3.71x | 93% | 0 |
| OpenMP static | 8 | 0.0991 | 6.10x | 76% | 0 |
| OpenMP static | 15 | 0.0617 | 9.79x | 65% | 0 |
| OpenMP dynamic | 1 | 0.6275 | 0.96x | 96% | 0 |
| OpenMP dynamic | 2 | 0.3183 | 1.90x | 95% | 0 |
| OpenMP dynamic | 4 | 0.1639 | 3.69x | 92% | 0 |
| OpenMP dynamic | 8 | 0.0981 | 6.16x | 77% | 0 |
| OpenMP dynamic | 15 | 0.0601 | 10.05x | 67% | 0 |
