# [TODO: Conference Paper Title — Multi-Domain Hallucination-Aware Agentic RAG]

> **[TODO: Fill in your published conference paper metadata before making the repository public]**
> - **Paper Title:** `[TODO: Exact Conference Paper Title]`
> - **Authors:** Suhas Sreenath Iyengar<sup>1</sup>, `[TODO: Co-Author 2]`, `[TODO: Co-Author 3]`
> - **Venue & Year:** `[TODO: Conference Name / Acronym, Year (e.g., ICML / ACL / IEEE ... 2026)]`
> - **Paper / Preprint Link:** `[TODO: Link to proceedings / arXiv / PDF]`

---

## Abstract Summary

`[TODO: Paste or summarize your official conference abstract here.]`

This codebase implements a **multi-domain, hallucination-aware multi-round agentic Retrieval-Augmented Generation (RAG)** framework built on top of [MA-RAG](https://github.com/NJU-RL/MA-RAG) (*From Conflict to Consensus: Boosting Medical Reasoning via Multi-Round Agentic RAG*, arXiv:2603.03292). It extends the original medical multi-round RAG pipeline with:

- **Domain Classification & Routing (`interactive_master_rag.py`):** Routes user queries across **Medical**, **Legal**, **Financial**, or **Other** (out-of-domain / nonsensical) categories and blocks unsupported queries at Layer 1.
- **3-Expert Multi-Round Debate Arena (`interactive_ma_rag.py`, `interactive_law_rag.py`, `interactive_finance_rag.py`):** Parallel specialized expert personas generate answers, cross-critique each other to catch hallucinations or unsupported claims, and synthesize a consensus response via a Moderator agent.
- **Consensus Judge & Safety Guardian Layer:** Evaluates inter-agent agreement and clinical/legal/financial confidence, triggering `[Safety Block]` responses on low-confidence, contradictory, or safety-critical prompts (`test_guardian.py`, `validate_guardian_benchmark.py`).
- **Groq / OpenAI-Compatible Inference & Graceful Offline Degradation (`microservice/CustomLanguageModel.py`, `utils.py`):** Supports Groq and vLLM OpenAI-compatible endpoints with rate-limit-aware retries and automatic zero-shot fallback when local retrieval/reranking microservices are offline.

![Architecture Diagram](./figs/architecture_diagram.png)

---

## Repository Structure

```text
MA-RAG/
├── .env.sample                             # Environment variable template (copy to .env)
├── .gitignore                              # Ignores secrets, .venv, caches, runs/, large weights
├── CITATION.cff                            # Citation metadata (fill in conference DOI/authors)
├── LICENSE                                 # Apache-2.0 license for source code
├── LICENSE-DATA                            # CC-BY-4.0 license for original docs/figures/benchmarks
├── NOTICE                                  # Upstream attribution (NJU-RL/MA-RAG, MedRAG)
├── README.md
├── requirements.txt                        # Core Python dependencies (pinned)
├── requirements_retriever.txt              # Optional GPU retriever/evaluator microservice pins
├── interactive_master_rag.py               # Multi-domain router + parallel Medical/Legal/Finance CLI
├── interactive_ma_rag.py                   # Medical 3-expert debate + Guardian safety CLI
├── interactive_law_rag.py                  # Legal 3-expert debate + statutory citation CLI
├── interactive_finance_rag.py              # Financial 3-expert debate + risk compliance CLI
├── ma_rag_entropy.py                       # Medical MCQ benchmark runner (intrinsic entropy)
├── ma_rag_evaluator.py                     # Medical MCQ benchmark runner (extrinsic evaluator)
├── train_bert.py                           # ModernBERT extrinsic evaluator training script
├── utils.py                                # Inference, parsing, metrics, offline-resilient clients
├── test_guardian.py                        # Unit test for Safety Guardian on contradictory inputs
├── validate_questions.py                   # 40-query multi-domain + OOD validation runner
├── validate_base_only.py                   # Zero-shot baseline runner on the 40-query suite
├── validate_finance_law_proper.py          # 60-query Legal & Financial live evaluation runner
├── validate_guardian_benchmark.py          # 10-query safety & hallucination-inducing benchmark
├── validation_matrix.md                    # Side-by-side validation report (Base vs. MA-RAG)
├── validation_results.json                 # Saved 40-query MA-RAG validation outputs
├── validation_results_base.json            # Saved 40-query base-model validation outputs
├── guardian_validation_results.json        # Saved 10-query Guardian safety benchmark outputs
├── generate_paper_figs.py                  # Generates paper comparison & architecture figures
├── generate_conference_plots.py            # Generates large-scale Legal/Finance benchmark plots
├── generate_finance_law_validation_figs.py # Generates 60-query Legal/Finance plots
├── generate_clean_results.py               # Helper script to export formatted validation summaries
├── generate_high_fidelity_results.py       # Synthetic/simulation result generator (60-query)
├── generate_high_fidelity_guardian_results.py # Synthetic/simulation Guardian output generator
├── generate_large_scale_results.py         # Synthetic/simulation result generator (200-query)
├── create_large_scale_dataset.py           # Generates large_scale_finance_law_benchmark.json
├── create_workflow_img.py                  # Renders workflow.png diagram
├── generate_ppt.py                         # Slide deck generator script
├── generate_validation_ppt.py              # Validation slide deck generator script
├── generate_finance_law_ppt.py             # Legal/Finance slide deck generator script
├── microservice/
│   ├── __init__.py
│   ├── CustomLanguageModel.py              # OpenAI / Groq / vLLM client with retry & logprob handling
│   ├── EvaluatorSystem.py                  # FastAPI reranker/evaluator service (ModernBERT / Qwen3)
│   └── RetrievalSystem.py                  # FastAPI BM25/dense retriever + MedCPT reranker service
├── scripts/
│   └── vllm_qwen3_8b.sh                    # vLLM server launch script for Qwen3-8B
├── datasets/
│   ├── MedQA.json                          # Medical QA benchmarks (from upstream MA-RAG)
│   ├── MedMCQA.json
│   ├── MedBullets.json
│   ├── MMLU-PRO.json
│   ├── MedXpertQA.json
│   ├── MedExpQA.json
│   ├── NEJM.json
│   ├── finance_law_benchmark.json          # 60-query Legal & Financial evaluation set
│   └── large_scale_finance_law_benchmark.json # 200-query synthetic LegalBench/FinanceBench-style set
└── figs/                                   # Paper, benchmark, and architecture figures (PNG/PDF)
```

---

## Installation

1. **Create and activate a virtual environment (Python 3.12+ recommended, verified on Python 3.13.7):**
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .venv\Scripts\Activate.ps1
   # Linux / macOS:
   source .venv/bin/activate
   ```

2. **Install core dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Optional — Install GPU retrieval/evaluator microservice dependencies:**
   If you plan to run the local `MedCorp` retrieval server (`microservice/RetrievalSystem.py`), extrinsic evaluator (`microservice/EvaluatorSystem.py`), or ModernBERT training (`train_bert.py`):
   ```bash
   pip install -r requirements_retriever.txt datasets peft
   ```

4. **Configure environment variables:**
   Copy `.env.sample` to `.env` and fill in your API credentials (never commit `.env`):
   ```bash
   cp .env.sample .env
   ```
   ```env
   BASE_URL="https://api.groq.com/openai/v1"   # or http://localhost:8000/v1 for local vLLM
   API_KEY="YOUR_API_KEY"
   DEFAULT_MODEL="llama-3.1-8b-instant"
   RETRIEVER_HOST="http://localhost:8990"
   RERANKER_HOST="http://localhost:8880"
   ```

---

## Dataset & Large Artifact Instructions

* **Included Evaluation Datasets (`datasets/`):** All 9 JSON evaluation files (`MedQA.json`, `MedMCQA.json`, `MedBullets.json`, `MMLU-PRO.json`, `MedXpertQA.json`, `MedExpQA.json`, `NEJM.json`, `finance_law_benchmark.json`, `large_scale_finance_law_benchmark.json`) are under 3.5 MB each (~8.1 MB total) and are included directly in `datasets/`.
* **External Medical Retrieval Corpus (`MedCorp`):** The full retrieval corpus (`PubMed`, `Textbooks`, `StatPearls`, `Wikipedia`) is multi-gigabyte and **must not** be committed to Git. Follow [MedRAG](https://github.com/Teddy-XiongGZ/MedRAG) to download `MedCorp` and place it under `./corpus/`.
* **Pretrained / Fine-Tuned Checkpoints:** Models referenced by the microservices (`Qwen/Qwen3-8B`, `Qwen/Qwen3-Reranker-0.6B`, `ncbi/MedCPT-Query-Encoder`, `ncbi/MedCPT-Cross-Encoder`, `answerdotai/ModernBERT-base`) are downloaded automatically from Hugging Face Hub or loaded from a local `checkpoints/` path (both `corpus/` and `checkpoints/` are gitignored).
* **Hosting Large Artifacts (>50 MB):** If you later distribute trained checkpoints, FAISS indexes, or large corpora for reproducibility, host them externally on **Hugging Face Hub** or **Zenodo** (for a citable DOI) rather than tracking large binaries in Git.

---

## Reproducing the Main Results

### 1. Interactive Multi-Domain & Safety CLI
Run the master router with Medical, Legal, Financial, and out-of-domain safety blocking:
```bash
python interactive_master_rag.py
```
Or launch a single domain arena directly:
```bash
python interactive_ma_rag.py       # Medical 3-expert debate + Guardian
python interactive_law_rag.py      # Legal 3-expert debate
python interactive_finance_rag.py  # Financial 3-expert debate
```

### 2. Optional Local Microservices (Retrieval, Evaluator, & vLLM)
When running full retrieval-grounded medical benchmarks (`MedCorp`):
```bash
# 1. Start local LLM server (optional if using Groq / OpenAI API)
bash scripts/vllm_qwen3_8b.sh

# 2. Start retrieval service
CUDA_VISIBLE_DEVICES=0 python microservice/RetrievalSystem.py \
  --retriever BM25 --reranker MedCPT-Cross-Encoder --corpus-name MedCorp --cuda 0 --port 8990

# 3. Start extrinsic evaluator service (optional)
CUDA_VISIBLE_DEVICES=0 python microservice/EvaluatorSystem.py \
  --model-name-or-path YOUR_CHECKPOINT_PATH --port 8880
```
*Note: `RetrievalService` and `RerankerSyetem` automatically fall back to offline mode when local microservices are unreachable.*

### 3. Medical Benchmark Evaluation (Upstream MA-RAG Protocol)
```bash
# MA-RAG (intrinsic entropy)
python ma_rag_entropy.py --dataset-path ./datasets/MedMCQA.json --model-name qwen3-8b --exp 0 --num-workers 8 --num-round 8

# MA-RAG (extrinsic evaluator)
python ma_rag_evaluator.py --dataset-path ./datasets/MedMCQA.json --model-name qwen3-8b --exp 0 --num-workers 8 --num-round 8
```

### 4. Multi-Domain & Safety Guardian Validation
```bash
# Unit test for Safety Guardian contradiction detection
python test_guardian.py

# 40-question multi-domain & OOD safety validation (Base vs. MA-RAG)
python validate_base_only.py
python validate_questions.py

# 60-question Legal & Financial live evaluation
python validate_finance_law_proper.py

# 10-question hallucination-inducing safety benchmark
python validate_guardian_benchmark.py
```

### 5. Reproducing Figures
```bash
python generate_paper_figs.py
python generate_finance_law_validation_figs.py
python generate_conference_plots.py
python create_workflow_img.py
```
*(Note: `generate_high_fidelity_results.py`, `generate_high_fidelity_guardian_results.py`, `generate_large_scale_results.py`, and `generate_clean_results.py` are synthetic/formatting helper utilities used during figure/slide prototyping; live LLM evaluations use `validate_*.py` and `ma_rag_*.py`.)*

---

## Licensing & Attribution

- **Source Code ([`LICENSE`](./LICENSE)):** Original code and extensions in this repository are licensed under the **Apache License 2.0**.
- **Documentation, Figures & Original Benchmarks ([`LICENSE-DATA`](./LICENSE-DATA)):** Original documentation, generated plots, `validation_matrix.md`, and the newly authored `finance_law_benchmark.json` / `large_scale_finance_law_benchmark.json` files are licensed under **CC-BY-4.0**.
- **Upstream & Third-Party Notices ([`NOTICE`](./NOTICE)):** This project builds on [NJU-RL/MA-RAG](https://github.com/NJU-RL/MA-RAG) (note: the upstream repository did not include a `LICENSE` file at clone time) and borrows retrieval components from [MedRAG](https://github.com/Teddy-XiongGZ/MedRAG). Bundled medical QA datasets (`MedQA`, `MedMCQA`, `MedBullets`, `MMLU-PRO`, `MedXpertQA`, `MedExpQA`, `NEJM`) remain subject to their respective upstream dataset licenses.

---

## Citation

If you use this repository or build upon our work, please cite our conference paper as well as the upstream MA-RAG paper:

```bibtex
@inproceedings{iyengar2026hallucination_marag,
  title     = {[TODO: Your Conference Paper Title]},
  author    = {Iyengar, Suhas Sreenath and [TODO: Co-Author 2] and [TODO: Co-Author 3]},
  booktitle = {[TODO: Proceedings of Conference Name (Venue Acronym)]},
  year      = {2026},
  url       = {[TODO: Paper / Repo URL]}
}

@inproceedings{wu2026marag,
  title     = {From Conflict to Consensus: Boosting Medical Reasoning via Multi-Round Agentic {RAG}},
  author    = {Wenhao Wu and Zhentao Tang and Yafu Li and Shixiong Kai and Mingxuan Yuan and Zhenhong Sun and Chunlin Chen and Zhi Wang},
  booktitle = {Forty-third International Conference on Machine Learning},
  year      = {2026},
  url       = {https://openreview.net/forum?id=S7lpdz7NAW}
}
```
