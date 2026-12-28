"""Week-1 figure: sub-question scores (author judgement, not measurements).

Regenerate: python3 code/make_figure.py
Output: figures/week1-subquestion-scores.png (1200x627)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Scores from notes/subquestions.md (1-5 per criterion, judgement after lit map)
criteria = ["Novelty", "Data today", "Feasible\n8-12 weeks", "Actionable\nvalue"]
scores = {
    "A. One threshold,\nunequal errors?": [4, 5, 5, 5],
    "B. Missing Catalan\nintent dataset": [4, 2, 3, 4],
    "C. Urdu vs\nRoman Urdu": [4, 2, 3, 4],
}
colors = ["#0b6e4f", "#8a8d93", "#c2c5cb"]

fig, ax = plt.subplots(figsize=(12, 6.27), dpi=100)
x = range(len(criteria))
width = 0.26
for i, (label, vals) in enumerate(scores.items()):
    bars = ax.bar([p + (i - 1) * width for p in x], vals, width=width,
                  label=f"{label}  ({sum(vals)}/20)", color=colors[i])
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.08, str(v),
                ha="center", fontsize=13, fontweight="bold")

ax.set_xticks(list(x))
ax.set_xticklabels(criteria, fontsize=14)
ax.set_ylim(0, 5.9)
ax.set_yticks(range(6))
ax.tick_params(labelsize=12)
ax.set_title("Week 1: which question can become a real paper in 8-12 weeks?",
             fontsize=19, fontweight="bold", pad=14)
ax.legend(fontsize=11.5, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3, frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.01, "Scores are author judgement after the literature map (notes/subquestions.md), not measurements. 2026-12-28",
         fontsize=10.5, color="#555555")
fig.tight_layout(rect=[0, 0.10, 1, 1])
fig.savefig("figures/week1-subquestion-scores.png")
fig.savefig("figures/week1-subquestion-scores.svg")
print("wrote figures/week1-subquestion-scores.png")
