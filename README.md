# Clinical Named Entity Recognition with LLMs

**DATA 266 — GenAI project** comparing prompt-based Llama 3.1 8B inference, a BioClinicalBERT baseline, and QLoRA fine-tuning on clinical and biomedical text.

## Overview

This repository implements an end-to-end clinical NER pipeline on a held-out test set of **5,915 documents** (from **10,654** training records). Methods are evaluated with **exact** and **fuzzy** (RapidFuzz ≥ 85) span-level F1.

| Strategy | Model | Exact F1 | Fuzzy F1 |
|----------|-------|----------|----------|
| **QLoRA fine-tuned** | Llama 3.1 8B | **0.865** | **0.886** |
| BioClinicalBERT | `emilyalsentzer/Bio_ClinicalBERT` | 0.850 | 0.884 |
| Few-shot prompting | Llama 3.1 8B | 0.460 | 0.592 |
| HTML span prompting | Llama 3.1 8B | 0.384 | 0.544 |
| Guideline + RAG | Llama 3.1 8B | 0.163 | 0.262 |
| Chain-of-thought (2-pass) | Llama 3.1 8B | 0.057 | 0.088 |

QLoRA and BioClinicalBERT substantially outperform zero-shot and few-shot Llama strategies. Full metrics live in [`outputs/reports/overall_exact_fuzzy_f1_all_strategies.csv`](outputs/reports/overall_exact_fuzzy_f1_all_strategies.csv).

![Strategy comparison](presentation_assets/01_main_comparison_bar.png)

## Repository layout

```
├── DATA266_Clinical_NER_COMPLETE_ALL_COMPONENTS_...ipynb   # Main pipeline notebook
├── requirements.txt
├── gather_results_for_ppt.py                               # Regenerate presentation charts
├── train_pool.json / test_pool.json                        # Train/test splits
├── ncbi_disease_records.json / ncbi_robustness.json        # Cross-domain NCBI evaluation
├── outputs/
│   ├── reports/                                            # Evaluation CSVs and summaries
│   └── figures/                                            # Auto-generated plots
└── presentation_assets/                                    # Slides-ready figures
```

Large artifacts (model weights, prediction JSON, RAG index, training checkpoints) are **not** committed. They are written under `outputs/` when you run the notebook.

## Requirements

- Windows or Linux with **Python 3.12**
- NVIDIA GPU with **≥ 16 GB VRAM** recommended (tested on RTX 4090)
- [Hugging Face](https://huggingface.co/) access to [`meta-llama/Meta-Llama-3.1-8B-Instruct`](https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct)

### Setup

```powershell
cd GenAI_Project
python -m venv clinical_ner_env
.\clinical_ner_env\Scripts\Activate.ps1
python -m pip install --upgrade pip setuptools wheel
python -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu126
python -m pip install -r requirements.txt
python -m ipykernel install --user --name clinical_ner_py312 --display-name "Clinical NER Python 3.12"
```

In the notebook configuration cell, set your Hugging Face token:

```python
HF_TOKEN = "hf_your_token_here"
```

## Running the pipeline

1. Clone this repo and place `train_pool.json` and `test_pool.json` in the project root (already included).
2. Open `DATA266_Clinical_NER_COMPLETE_ALL_COMPONENTS_Llama_BioClinicalBERT_QLoRA_Windows_Py312.ipynb` with the **Clinical NER Python 3.12** kernel.
3. Run all cells. The notebook:
   - Builds a fresh RAG index from the training split
   - Runs four Llama prompt strategies (HTML span, few-shot, guideline+RAG, CoT)
   - Trains BioClinicalBERT and QLoRA adapters from scratch
   - Computes per-entity metrics, bootstrap CIs, Wilcoxon tests, and NCBI cross-domain robustness
4. Regenerate slide figures (optional):

```powershell
python gather_results_for_ppt.py
```

## Methods

- **HTML span** — Structured markup for entity boundaries in model output  
- **Few-shot** — In-context examples from the training pool  
- **Guideline + RAG** — Clinical annotation rules with retrieval-augmented context  
- **CoT (2-pass)** — Candidate discovery then formatted extraction  
- **BioClinicalBERT** — Token classification with sliding-window inference  
- **QLoRA** — 4-bit NF4 fine-tuning of Llama 3.1 8B via PEFT  

Entity types include clinical categories such as **problem**, **treatment**, and **test**, aligned with the BC5CDR-style schema used in the project data.

## Results and analysis

- **Aggregate metrics:** `outputs/reports/overall_exact_fuzzy_f1_all_strategies.csv`  
- **Per entity type:** `outputs/reports/per_entity_type_exact_fuzzy_f1_all_strategies.csv`  
- **Significance:** bootstrap CIs and Wilcoxon pairwise tests vs. best exact doc-F1  
- **Cross-domain:** NCBI Disease robustness (`ncbi100_fast_*`, `ncbi500_final_*` reports)  
- **Qualitative errors:** `outputs/reports/qualitative_error_analysis.md`  

## License and data

Model weights are subject to their respective Hugging Face licenses (Meta Llama, BioClinicalBERT). Dataset JSON files are derived from public biomedical NER corpora used in the course project; do not redistribute outside course requirements without checking original source terms.

## Author

[aj1575](https://github.com/aj1575)
