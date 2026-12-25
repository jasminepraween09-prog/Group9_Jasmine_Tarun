#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
SIZE=${1:-2048}; RADIUS=${2:-5}
CORES=$( (sysctl -n hw.ncpu 2>/dev/null || nproc) )
MAXT=${3:-$CORES}; REPEATS=${4:-5}
OMP_FLAGS=""
if [ "$(uname)" = "Darwin" ]; then
  P=$(brew --prefix libomp 2>/dev/null || true)
  if [ -n "$P" ] && [ -d "$P/lib" ]; then
    OMP_FLAGS="-Xpreprocessor -fopenmp -I$P/include -L$P/lib -lomp"
  else
    echo ">> libomp not found: building WITHOUT OpenMP. Run: brew install libomp"
  fi
else
  OMP_FLAGS="-fopenmp"
fi
c++ -O2 -std=c++17 -pthread $OMP_FLAGS bilateral.cpp -o bilateral
echo ">> benchmark: ${SIZE}x${SIZE}, radius ${RADIUS}, up to ${MAXT} threads, ${REPEATS} repeats (median)"
./bilateral bench "$SIZE" "$RADIUS" "$MAXT" "$REPEATS" > results.csv
python3 plot.py results.csv --label "${SIZE}x${SIZE}, radius ${RADIUS}, ${CORES} cores"
echo ">> done: results.csv speedup.png efficiency.png results_table.md"
