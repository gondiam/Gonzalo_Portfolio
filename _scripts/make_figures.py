"""Figures for the portfolio page. Numbers are copied from each project's README.

Run from the repo root: uv run --no-project --with matplotlib python _scripts/make_figures.py
"""

import matplotlib.pyplot as plt

BLUE, TEXT, MUTED, GRID = "#257de0", "#191919", "#666666", "#d9d9d9"
plt.rcParams.update({
    "font.size": 11, "text.color": TEXT, "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": TEXT, "axes.edgecolor": GRID,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
})


def forest(ax, rows, ref=None, fmt="{:+.1f}"):
    """Point estimates with 95% CIs, first row on top. rows: (label, est, lo, hi)."""
    for y, (label, est, lo, hi) in enumerate(reversed(rows)):
        ax.plot([lo, hi], [y, y], color=BLUE, lw=2, solid_capstyle="round")
        ax.plot(est, y, "o", color=BLUE, ms=8, mec="white", mew=2)
        ax.annotate(fmt.format(est), (est, y), xytext=(0, 9), textcoords="offset points",
                    ha="center", color=TEXT)
    ax.set_yticks(range(len(rows)), [r[0] for r in reversed(rows)])
    ax.tick_params(axis="y", length=0)
    if ref is not None:
        ax.axvline(ref, color=MUTED, lw=1)
    ax.grid(axis="x", color=GRID, lw=0.5)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.tight_layout()
    fig.savefig(f"images/{name}", dpi=200, facecolor="white")


# right-sizing-noninferiority, README results table
rows = [
    ("4B vs 8B", -9.2, -12.0, -6.4),
    ("4B in 4-bit vs fp16", -3.3, -5.1, -1.5),
    ("Cascade 4B→8B vs 8B", -2.4, -3.9, -0.8),
    ("Control: 1.7B vs 8B", -23.4, -26.6, -20.2),
]
margins = [-4, -2, -2, None]
fig, ax = plt.subplots(figsize=(8, 3.2))
forest(ax, rows, ref=0)
for y, m in enumerate(reversed(margins)):
    if m is not None:
        ax.plot([m, m], [y - 0.2, y + 0.2], color=MUTED, lw=1.5, ls=(0, (2, 2)))
ax.annotate("margin", (-4, 3.35), ha="center", color=MUTED, fontsize=9)
ax.set_ylim(-0.6, 3.6)
ax.set_xlabel("Accuracy difference on MedQA, points (95% CI)")
save(fig, "right_sizing_forest.png")

# sft-dpo-eval, README tables (PubMedQA test set and MMLU, 500 questions each)
stages = ["Base", "SFT", "SFT + DPO"]
fig, axes = plt.subplots(1, 2, figsize=(8, 3.2), sharey=True)
for ax, title, acc in [(axes[0], "PubMedQA (the task)", [38.6, 71.7, 70.7]),
                       (axes[1], "MMLU (general knowledge)", [64.2, 57.2, 56.6])]:
    ax.bar(stages, acc, width=0.55, color=BLUE)
    for x, v in enumerate(acc):
        ax.annotate(f"{v:.1f}%", (x, v), xytext=(0, 4), textcoords="offset points",
                    ha="center", color=TEXT)
    ax.set_title(title, loc="left", fontsize=11, color=TEXT)
    ax.set_ylim(0, 85)
    ax.tick_params(axis="both", length=0)
    ax.set_yticks([])
fig.text(0.01, 0.01, "Accuracy. SFT gained +33.1 points [27.4, 38.9]; DPO then changed it by −1.0 [−1.9, −0.1].",
         color=MUTED, fontsize=9)
fig.tight_layout(rect=(0, 0.06, 1, 1))
fig.savefig("images/sft_dpo_accuracy.png", dpi=200, facecolor="white")

# llm-judge-stats, README MT-Bench example
rows = [
    ("Human vs human", 0.503, 0.458, 0.549),
    ("GPT-4 vs humans", 0.505, 0.472, 0.537),
    ("GPT-4 vs humans,\nlabels as GPT-4 saw them", 0.380, 0.341, 0.419),
]
fig, ax = plt.subplots(figsize=(8, 2.8))
forest(ax, rows, fmt="{:.2f}")
ax.set_xlim(0.3, 0.6)
ax.set_ylim(-0.5, 2.6)
ax.set_xlabel("Kappa on MT-Bench (95% CI)")
save(fig, "judge_kappa.png")

# bayesian-judge-calibration, README table, 20 human labels
methods = ["Humans only", "Rogan-Gladen + bootstrap", "Bayes (judge + humans)"]
rmse = [0.110, 0.120, 0.067]
fig, ax = plt.subplots(figsize=(8, 2.4))
ax.barh(methods[::-1], rmse[::-1], height=0.5, color=BLUE)
for y, v in enumerate(rmse[::-1]):
    ax.annotate(f"{v:.3f}", (v, y), xytext=(6, 0), textcoords="offset points", va="center", color=TEXT)
ax.set_xlim(0, 0.14)
ax.set_xticks([])
ax.tick_params(axis="y", length=0)
ax.spines["bottom"].set_visible(False)
ax.set_xlabel("Error with 20 human labels (RMSE, lower is better)")
save(fig, "bayes_rmse.png")
