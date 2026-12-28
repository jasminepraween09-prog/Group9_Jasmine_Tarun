"""Make speedup.png, efficiency.png and results_table.md from results.csv.
Usage: python3 plot.py results.csv --label "2048x2048, radius 5, 15 cores"
Needs: pip3 install matplotlib
"""
import argparse, csv
from collections import OrderedDict
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ap = argparse.ArgumentParser()
ap.add_argument("csv")
ap.add_argument("--label", default="")
args = ap.parse_args()

rows = list(csv.DictReader(open(args.csv)))
series = OrderedDict()
for r in rows:
    if r["method"] == "sequential":
        seq_time = float(r["time_s"])
        continue
    series.setdefault(r["method"], []).append(
        (int(r["threads"]), float(r["time_s"]), float(r["speedup"]),
         float(r["efficiency"]), float(r["max_diff"])))

# fixed slot order (blue, orange, aqua, yellow, purple), one marker shape per series
STYLE = [("#257de0", "o"), ("#f47230", "s"), ("#00b894", "^"), ("#f2a600", "D"), ("#8e44ad", "v")]
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
threads = sorted({t for s in series.values() for t, *_ in s})

def chart(col, ylabel, title, fname, ideal):
    fig, ax = plt.subplots(figsize=(8, 4.8), dpi=200)
    ax.set_facecolor("white")
    if ideal:
        ax.plot([threads[0], threads[-1]], [threads[0], threads[-1]],
                ls=(0, (4, 3)), lw=1.5, color=MUTED, label="Ideal (linear)", zorder=1)
    else:
        ax.axhline(1.0, ls=(0, (4, 3)), lw=1.5, color=MUTED, label="Ideal (100%)", zorder=1)
    for (name, pts), (color, mk) in zip(series.items(), STYLE):
        xs = [p[0] for p in pts]; ys = [p[col] for p in pts]
        ax.plot(xs, ys, lw=2, color=color, marker=mk, markersize=8,
                markeredgecolor="white", markeredgewidth=1.5, label=name, zorder=3)
    ax.set_xticks(threads)
    ax.set_xlabel("Threads", color=MUTED); ax.set_ylabel(ylabel, color=MUTED)
    ax.set_ylim(bottom=0)
    ax.grid(axis="y", color=GRID, lw=1); ax.set_axisbelow(True)
    for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#bbbbbb")
    ax.tick_params(colors=MUTED, length=0)
    ax.set_title(title, loc="left", color=INK, fontsize=13, fontweight="bold", pad=24)
    ax.text(0, 1.03, args.label, transform=ax.transAxes, color=MUTED, fontsize=9.5)
    ax.legend(frameon=False, labelcolor=INK, fontsize=9.5, loc="upper left" if ideal else "lower left")
    fig.tight_layout(); fig.savefig(fname, facecolor="white"); plt.close(fig)

chart(2, "Speedup (x faster than sequential)", "Speedup vs number of threads", "speedup.png", True)
chart(3, "Efficiency (speedup / threads)", "Efficiency vs number of threads", "efficiency.png", False)

# table view (also the accessible alternative to the colour-coded lines)
with open("results_table.md", "w") as f:
    f.write(f"Sequential baseline: {seq_time:.4f} s ({args.label})\n\n")
    f.write("| Method | Threads | Time (s) | Speedup | Efficiency | Max diff vs sequential |\n|---|---|---|---|---|---|\n")
    for name, pts in series.items():
        for t, tm, sp, ef, md in pts:
            f.write(f"| {name} | {t} | {tm:.4f} | {sp:.2f}x | {ef*100:.0f}% | {md:g} |\n")
print("wrote speedup.png efficiency.png results_table.md")
