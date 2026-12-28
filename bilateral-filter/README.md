# Parallel Bilateral Filter: Making Noisy Photos Clean, Faster

**Team 9:** Jasmine Praween, Tarun Raj
Multi-Core Programming, Phase 2

## 1. What is the problem?

Photos taken in the dark often look grainy. This grain is called **noise**.

A normal blur removes the noise, but it also makes the edges blurry.
A **bilateral filter** is a smart blur: it removes the noise but keeps the edges sharp.

The problem: this filter is **slow**, because every pixel has to look at many neighbours.

The good news: every pixel can be cleaned **on its own**.
So we can split the image between several CPU cores, and they all work **at the same time**.

## 2. What did we change from Phase 1 to Phase 2?

**Phase 1:** one normal (sequential) version and one parallel version.

**Phase 2:** we added more ways to do the parallel work, and we measured them properly:
- 5 parallel versions instead of 1
- A test that runs each version with 1, 2, 4, 8 and 10 threads
- Charts that show the results

## 3. How is the code organised?

The code is split into small parts (classes). Each part has one job:

| Part | Its job |
|---|---|
| `Image` | Holds the picture |
| `NoiseGenerator` | Makes a test picture and adds noise |
| `BilateralFilter` | The cleaning math (shared by all versions) |
| `SequentialFilter` | Cleans with 1 core |
| `ParallelFilter` | Cleans with many threads, equal parts |
| `DynamicFilter` | Cleans with many threads, small pieces taken one by one |
| `PthreadFilter` | Same as ParallelFilter, but with Pthreads |
| `OpenMPFilter` | Same idea, written with OpenMP |
| `Metrics` | Measures time, checks the result is correct |

All versions use **the same cleaning math**. The only difference is how they split the work.
That makes the comparison fair.

## 4. Which methods did we use, and why?

- **std::thread (equal parts):** our first version. Each thread gets the same number of rows.
- **std::thread (small pieces):** threads take small pieces of 16 rows, one after another.
  A fast core just takes more pieces. This helps when some cores are faster than others.
- **Pthreads:** the older, lower-level way to make threads. It shows what std::thread does for us.
- **OpenMP:** the same idea in just one line of code (`#pragma`). Easier to write, but less control.

## 5. How do the threads avoid problems? (synchronization)

- **No two threads write the same pixel.** Each thread only writes its own rows.
  So the threads never get in each other's way, and we don't need locks.
- **Waiting at the end (join).** The main program waits until all threads are finished
  before it uses the result.
- **A safe counter (small-pieces version).** Threads use a shared counter to know which rows
  to take next. It is an *atomic* counter, so two threads can never take the same rows.
- **OpenMP waits automatically** at the end of the loop.

## 6. How to run it

```bash
c++ -O2 -std=c++17 -pthread bilateral.cpp -o bilateral
./bilateral 1024 5 4
```

The three numbers are: picture size, filter size, number of threads.

To run the full test and make the charts:

```bash
bash bench.sh
```

## 7. Results

Picture: 2048 × 2048 pixels. Computer: Mac with 10 cores.
With 1 core, cleaning takes about **0.64 seconds**.

How many times faster each version is:

| Threads | std::thread equal | std::thread pieces | Pthreads | OpenMP equal | OpenMP pieces |
|---|---|---|---|---|---|
| 2 | 1.9× | 1.9× | 1.9× | 1.8× | 1.8× |
| 4 | 3.1× | 3.3× | 3.2× | 3.1× | 3.2× |
| 8 | 4.0× | 4.4× | 4.3× | 4.2× | 4.2× |
| 10 | 4.9× | 4.9× | 4.6× | 4.7× | 4.6× |

All versions give **exactly the same picture** as the 1-core version, so they are all correct.

![Speedup](speedup.png)
![Efficiency](efficiency.png)

### What do the results mean?

- **With 2 threads, it is almost 2 times faster.** Very good.
- **After 4 threads, it gets less good.** The Mac has some fast cores and some slower cores.
  Extra threads land on the slower cores, so they help less.
- **With 10 threads, it is about 5 times faster, not 10.** Reasons:
  some cores are slower, all cores share the same memory, and starting threads takes time.
  This is **Amdahl's Law**: the parts that can't be sped up limit the total speedup.
- **All 5 versions are almost equally fast.** Every row has the same amount of work,
  so equal parts are already fair. The differences are very small.

## 8. What we will do next

- Use **real photos** instead of our test picture
- Support **colour** photos
- Try a **bigger filter** (more work per pixel)
- Compare with a computer where **all cores are the same speed**
