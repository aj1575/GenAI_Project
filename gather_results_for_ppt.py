"""
gather_results_for_ppt.py
Run this script to produce all charts, tables and a summary PNG
for the DATA 266 Clinical NER presentation.

Output folder: <project_root>/presentation_assets/
"""
from pathlib import Path
import json
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.colors import LinearSegmentedColormap

# ── paths ──────────────────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).parent
REPORT_DIR   = PROJECT_ROOT / 'outputs' / 'reports'
FIG_DIR_SRC  = PROJECT_ROOT / 'outputs' / 'figures'
OUT_DIR      = PROJECT_ROOT / 'presentation_assets'
OUT_DIR.mkdir(exist_ok=True)

# ── palette ────────────────────────────────────────────────────────────────
NAVY  = '#0D1B2A'
TEAL  = '#00B4D8'
CORAL = '#E76F51'
GREY  = '#F4F4F4'

# ── helpers ────────────────────────────────────────────────────────────────
SHORT = {
    'llama31_8b__html_span':        'HTML Span\n(Llama)',
    'llama31_8b__few_shot':         'Few-Shot\n(Llama)',
    'llama31_8b__guideline_fixed':  'Guideline+RAG\n(Llama)',
    'llama31_8b__cot_fixed':        'CoT 2-Pass\n(Llama)',
    'bert_fresh':                   'BioClinical\nBERT',
    'llama31_8b_qlora__finetuned':  'QLoRA\nFine-tuned',
}

# ─────────────────────────────────────────────────────────────────────────
# 1. MAIN COMPARISON — Grouped bar chart (Exact + Fuzzy F1)
# ─────────────────────────────────────────────────────────────────────────
df = pd.read_csv(REPORT_DIR / 'overall_exact_fuzzy_f1_all_strategies.csv')
df['label'] = df['strategy_key'].map(SHORT).fillna(df['strategy_key'])
df = df.sort_values('f1_exact', ascending=True).reset_index(drop=True)

fig, ax = plt.subplots(figsize=(12, 6), facecolor='white')
y = np.arange(len(df))
h = 0.35
bars_e = ax.barh(y + h/2, df['f1_exact'], h, label='Exact F1',  color=NAVY,  edgecolor='white')
bars_f = ax.barh(y - h/2, df['f1_fuzzy'], h, label='Fuzzy F1',  color=TEAL,  edgecolor='white')

for bar in bars_e:
    w = bar.get_width()
    ax.text(w + 0.005, bar.get_y() + bar.get_height()/2, f'{w:.3f}',
            va='center', ha='left', fontsize=10, color=NAVY, fontweight='bold')
for bar in bars_f:
    w = bar.get_width()
    ax.text(w + 0.005, bar.get_y() + bar.get_height()/2, f'{w:.3f}',
            va='center', ha='left', fontsize=10, color='#006080')

ax.axvline(0.5, color=CORAL, linestyle='--', linewidth=1.2, label='F1 = 0.5 threshold')
ax.set_yticks(y)
ax.set_yticklabels(df['label'], fontsize=11)
ax.set_xlabel('F1 Score', fontsize=12)
ax.set_title('Clinical NER: Exact & Fuzzy F1 by Strategy\n(5,915 held-out test records)',
             fontsize=13, fontweight='bold', color=NAVY)
ax.set_xlim(0, 1.05)
ax.legend(fontsize=11)
ax.spines[['top', 'right']].set_visible(False)

# Star the best
best_idx = df['f1_exact'].idxmax()
ax.annotate('🏆 Best', xy=(df.loc[best_idx, 'f1_exact'], best_idx + h/2),
            xytext=(df.loc[best_idx, 'f1_exact'] + 0.08, best_idx + h/2),
            fontsize=11, color=CORAL, fontweight='bold',
            arrowprops=dict(arrowstyle='->', color=CORAL, lw=1.5))

fig.tight_layout()
out = OUT_DIR / '01_main_comparison_bar.png'
fig.savefig(out, dpi=180, bbox_inches='tight')
plt.close(fig)
print(f'Saved: {out}')

# ─────────────────────────────────────────────────────────────────────────
# 2. PER-ENTITY F1 HEATMAP
# ─────────────────────────────────────────────────────────────────────────
edf = pd.read_csv(REPORT_DIR / 'per_entity_type_exact_fuzzy_f1_all_strategies.csv')
exact = edf[edf['match'] == 'exact'].copy()
exact['label'] = exact['strategy_key'].map(SHORT).fillna(exact['strategy_key'])
pivot = exact.pivot_table(index='label', columns='entity_type', values='f1', aggfunc='first')
pivot = pivot.reindex(columns=['problem', 'treatment', 'test', 'drug'])
order = df['label'].tolist()
pivot = pivot.reindex([l for l in order if l in pivot.index])

cmap = LinearSegmentedColormap.from_list('ner', ['#FFEBEE', '#FFD54F', '#81C784'])
fig, ax = plt.subplots(figsize=(8, len(pivot) * 0.75 + 1.2), facecolor='white')
im = ax.imshow(pivot.values, cmap=cmap, vmin=0, vmax=1, aspect='auto')
ax.set_xticks(range(len(pivot.columns)))
ax.set_xticklabels([c.upper() for c in pivot.columns], fontsize=12, fontweight='bold', color=NAVY)
ax.set_yticks(range(len(pivot.index)))
ax.set_yticklabels(pivot.index, fontsize=11)
for r in range(pivot.shape[0]):
    for c in range(pivot.shape[1]):
        v = pivot.values[r, c]
        color = 'white' if v > 0.7 else NAVY
        ax.text(c, r, f'{v:.3f}', ha='center', va='center', fontsize=11,
                fontweight='bold', color=color)
ax.set_title('Per-Entity Exact F1 by Strategy', fontsize=13, fontweight='bold', color=NAVY, pad=14)
plt.colorbar(im, ax=ax, fraction=0.03, pad=0.04, label='Exact F1')
fig.tight_layout()
out = OUT_DIR / '02_entity_f1_heatmap.png'
fig.savefig(out, dpi=180, bbox_inches='tight')
plt.close(fig)
print(f'Saved: {out}')

# ─────────────────────────────────────────────────────────────────────────
# 3. CROSS-DOMAIN NCBI RESULTS
# ─────────────────────────────────────────────────────────────────────────
ncbi = pd.read_csv(REPORT_DIR / 'ncbi500_final_overall_exact_fuzzy_f1.csv')
ncbi_short = {
    'ncbi500_final_llama31_8b__few_shot':        'Llama\nFew-Shot',
    'ncbi500_final_llama31_8b_qlora__finetuned': 'Llama\nQLoRA',
    'ncbi500_final_bert__fresh':                 'BioClinical\nBERT',
}
ncbi['label'] = ncbi['strategy_key'].map(ncbi_short).fillna(ncbi['strategy_key'])

fig, ax = plt.subplots(figsize=(8, 4.5), facecolor='white')
x = np.arange(ncbi['label'].nunique())
labels = ncbi.drop_duplicates('label')['label'].tolist()
exact_vals = ncbi[ncbi['match'] == 'exact'].set_index('label').loc[labels, 'f1'].values
fuzzy_vals = ncbi[ncbi['match'] == 'fuzzy'].set_index('label').loc[labels, 'f1'].values
w = 0.32
ax.bar(x - w/2, exact_vals, w, label='Exact F1', color=NAVY)
ax.bar(x + w/2, fuzzy_vals, w, label='Fuzzy F1', color=TEAL)
for xi, (ev, fv) in enumerate(zip(exact_vals, fuzzy_vals)):
    ax.text(xi - w/2, ev + 0.01, f'{ev:.3f}', ha='center', va='bottom', fontsize=10, color=NAVY, fontweight='bold')
    ax.text(xi + w/2, fv + 0.01, f'{fv:.3f}', ha='center', va='bottom', fontsize=10, color='#006080')
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=12)
ax.set_ylabel('F1 Score', fontsize=11)
ax.set_ylim(0, 1.0)
ax.set_title('Cross-Domain Robustness: NCBI Disease (500 records, zero-shot transfer)',
             fontsize=12, fontweight='bold', color=NAVY)
ax.legend(fontsize=11)
ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
out = OUT_DIR / '03_ncbi_cross_domain.png'
fig.savefig(out, dpi=180, bbox_inches='tight')
plt.close(fig)
print(f'Saved: {out}')

# ─────────────────────────────────────────────────────────────────────────
# 4. SUMMARY TABLE (saved as PNG image)
# ─────────────────────────────────────────────────────────────────────────
summary_data = {
    'Strategy':          ['QLoRA Fine-tuned', 'BioClinicalBERT', 'Few-Shot (Llama)', 'HTML Span (Llama)', 'Guideline+RAG (Llama)', 'CoT 2-Pass (Llama)'],
    'Exact F1':          ['0.865 🏆', '0.850', '0.460', '0.384', '0.163', '0.057'],
    'Fuzzy F1':          ['0.886 🏆', '0.884', '0.592', '0.544', '0.262', '0.088'],
    'Precision':         ['0.891', '0.840', '0.417', '0.339', '0.272', '0.157'],
    'Recall':            ['0.841', '0.859', '0.513', '0.443', '0.116', '0.035'],
}
sdf = pd.DataFrame(summary_data)

fig, ax = plt.subplots(figsize=(13, 3.2), facecolor='white')
ax.axis('off')
tbl = ax.table(
    cellText=sdf.values,
    colLabels=sdf.columns,
    cellLoc='center',
    loc='center',
)
tbl.auto_set_font_size(False)
tbl.set_fontsize(11)
tbl.scale(1, 1.8)
for (row, col), cell in tbl.get_celld().items():
    if row == 0:
        cell.set_facecolor(NAVY)
        cell.set_text_props(color='white', fontweight='bold')
    elif row == 1:
        cell.set_facecolor('#E8F8FF')
    elif row % 2 == 0:
        cell.set_facecolor(GREY)
    cell.set_edgecolor('white')
ax.set_title('Full Strategy Comparison — Clinical NER on 5,915 Test Records',
             fontsize=12, fontweight='bold', color=NAVY, pad=8)
fig.tight_layout()
out = OUT_DIR / '04_summary_table.png'
fig.savefig(out, dpi=180, bbox_inches='tight')
plt.close(fig)
print(f'Saved: {out}')

# ─────────────────────────────────────────────────────────────────────────
# 5. QLoRA vs BERT entity comparison (side-by-side)
# ─────────────────────────────────────────────────────────────────────────
entity_types = ['problem', 'treatment', 'test', 'drug']
qlora_scores = [0.836, 0.502, 0.636, 0.942]
bert_scores  = [0.826, 0.501, 0.753, 0.908]

x = np.arange(len(entity_types))
fig, ax = plt.subplots(figsize=(9, 4.5), facecolor='white')
ax.bar(x - 0.2, qlora_scores, 0.38, label='QLoRA Fine-tuned', color=CORAL)
ax.bar(x + 0.2, bert_scores,  0.38, label='BioClinicalBERT',  color=NAVY)
for xi, (q, b) in enumerate(zip(qlora_scores, bert_scores)):
    ax.text(xi - 0.2, q + 0.01, f'{q:.3f}', ha='center', va='bottom', fontsize=10, color=CORAL, fontweight='bold')
    ax.text(xi + 0.2, b + 0.01, f'{b:.3f}', ha='center', va='bottom', fontsize=10, color=NAVY,  fontweight='bold')
ax.set_xticks(x)
ax.set_xticklabels([e.upper() for e in entity_types], fontsize=12, fontweight='bold')
ax.set_ylabel('Exact F1', fontsize=11)
ax.set_ylim(0, 1.05)
ax.set_title('QLoRA vs BioClinicalBERT — Per-Entity Exact F1', fontsize=13, fontweight='bold', color=NAVY)
ax.legend(fontsize=11)
ax.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
out = OUT_DIR / '05_qlora_vs_bert_entity.png'
fig.savefig(out, dpi=180, bbox_inches='tight')
plt.close(fig)
print(f'Saved: {out}')

# ─────────────────────────────────────────────────────────────────────────
# 6. Copy existing figures
# ─────────────────────────────────────────────────────────────────────────
import shutil
for src_fig in FIG_DIR_SRC.glob('*.png'):
    dest = OUT_DIR / f'orig_{src_fig.name}'
    shutil.copy2(src_fig, dest)
    print(f'Copied: {dest}')

# ─────────────────────────────────────────────────────────────────────────
# DONE
# ─────────────────────────────────────────────────────────────────────────
print(f'\n✅ All assets saved to: {OUT_DIR}')
print('Files:')
for f in sorted(OUT_DIR.glob('*.png')):
    print(f'  {f.name}')
