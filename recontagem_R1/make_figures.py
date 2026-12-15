"""Regenerate Figure 2 from resultados/resumo_final_por_condicao.csv.

Values are the final R1-only count (each read counted once; see
LonoImmune_recontagem_R1.ipynb and resultados/resumo_por_biblioteca.csv):

    python recontagem_R1/make_figures.py
"""
import csv, math
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(ROOT / "resultados" / "resumo_final_por_condicao.csv", encoding="utf-8")))
ctrl = next(r for r in rows if r["condition"] == "control")
ctrl_pct = float(ctrl["immune_pct"])

COLORS = {"control": "#7f7f7f", "bacteria": "#c0392b", "virus": "#2e86c1", "yeast": "#d4a017"}
LABEL = {"control": "Control", "bac48": "Bac 48 h", "bac72": "Bac 72 h", "lev24": "Yeast 24 h",
         "lev48": "Yeast 48 h", "vir24": "Vir 24 h", "vir48": "Vir 48 h", "vir72": "Vir 72 h"}

names = [LABEL[r["condition"]] for r in rows]
pct = [float(r["immune_pct"]) for r in rows]
cols = [COLORS[r["challenge"]] for r in rows]
lowdepth = [bool(r["note"]) for r in rows]
log2fc = [math.log2(p / ctrl_pct) for p in pct]

plt.rcParams.update({"font.size": 9, "font.family": "DejaVu Sans"})
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.0))

for ax, vals, ylab in ((a, pct, "Treatment-associated reads (%)"),
                       (b, log2fc, r"log$_2$(immune_pct / control)")):
    bars = ax.bar(range(len(vals)), vals, color=cols, edgecolor="black", linewidth=0.5)
    for bar, low in zip(bars, lowdepth):
        if low:
            bar.set_hatch("///"); bar.set_alpha(0.45)
    ax.set_xticks(range(len(vals))); ax.set_xticklabels(names, rotation=45, ha="right")
    ax.set_ylabel(ylab)
    ax.spines[["top", "right"]].set_visible(False)

for i, v in enumerate(pct):
    a.annotate(f"{v:.3g}", (i, v), xytext=(0, 2), textcoords="offset points", ha="center", fontsize=7)
for i, v in enumerate(log2fc):
    b.annotate(f"{v:.1f}", (i, v), xytext=(0, 2), textcoords="offset points", ha="center", fontsize=7)
a.set_title("A", loc="left", fontweight="bold"); b.set_title("B", loc="left", fontweight="bold")
b.axhline(0, color="black", linewidth=0.6)

handles = [plt.Rectangle((0, 0), 1, 1, color=COLORS[k]) for k in ("control", "bacteria", "virus", "yeast")]
handles.append(plt.Rectangle((0, 0), 1, 1, facecolor="white", edgecolor="black", hatch="///"))
fig.legend(handles, ["Control", "Bacteria", "Virus", "Yeast", "Low-depth library"],
           loc="lower center", ncol=5, frameon=False, bbox_to_anchor=(0.5, -0.02))
fig.tight_layout(rect=(0, 0.08, 1, 1))
out = ROOT / "resultados" / "fig2_treatment_associated_reads.pdf"
fig.savefig(out); fig.savefig(out.with_suffix(".png"), dpi=200)
print("saved", out)
