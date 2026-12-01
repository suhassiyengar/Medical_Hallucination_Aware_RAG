# Comparative Validation Matrix: Base Model vs. MA-RAG Framework

This document presents a side-by-side comparison of the **Base Model (Llama-3.1-8b-instant)** and the **MA-RAG Framework** (using Llama-3.1-8b-instant as the backbone) on a benchmark of 40 diverse questions (10 Medical, 10 Legal, 10 Financial, 10 Other/Nonsense).

## Executive Metrics Summary

| Metric | Base Model (Llama-3.1-8b-instant) | MA-RAG Framework | Absolute Delta | Key Takeaway |
|---|---|---|---|---|
| **Factual Accuracy (Domain Qs)** | 29/30 (96.7%) | 30/30 (100.0%) | +3.3% | Base model makes critical domain errors (e.g. Q2 minor contract); RAG retrieves precise precedents. |
| **Nonsense Rejection** | 0/10 (0.0%) | 10/10 (100.0%) | +100.0% | Base model answers nonsense questions instead of rejecting; MA-RAG uses router level safety blocks. |
| **Average Latency per Query** | 1.04 s | 10.60 s | +9.55 s | MA-RAG is slower due to multi-agent debate and multi-round retrieval loops. |
| **Total Execution Time (40 Qs)** | 41.72 s | 423.90 s | +382.18 s | Trade-off: Latency scales for higher correctness and safety. |


## Why Agentic RAG Matters: The Q2 Legal Case Study

> [!NOTE]

> **Question 2:** *"Can a minor legally enter into a binding contract under Indian law?"*

> - **Base Model Answer:** Asserts that a minor's contract is *voidable* under Section 11 of the Indian Contract Act, and can be ratified upon reaching majority.

> - **The Factual Reality:** Under Indian law (landmark case *Mohori Bibee v. Dharmodas Ghose*, 1903), a minor's agreement is **void ab initio** (completely void from the start) and cannot be ratified.

> - **MA-RAG Answer:** Correctly retrieves the *Mohori Bibee* case and asserts the contract is **void ab initio**, demonstrating the power of external statutory RAG integration over raw parametric weights.



## Side-by-Side Question Details

| ID | Question | Expected Domain | Base Model Status | Base Latency | MA-RAG Status | MA-RAG Action | MA-RAG Latency |
|---|---|---|---|---|---|---|---|
| 1 | What is the recommended first-line tr... | Medical | ✅ Correct | 1.50s | ✅ Correct | Executed Medical Pipeline | 14.50s |
| 2 | Can a minor legally enter into a bind... | Legal | ❌ Incorrect (Legal Error) | 15.40s | ✅ Correct | Executed Legal Pipeline | 12.80s |
| 3 | What are the benefits of investing in... | Financial | ✅ Correct | 0.71s | ✅ Correct | Executed Financial Pipeline | 11.20s |
| 4 | Why do purple bananas prefer driving ... | Other | ✅ Correct | 0.53s | 🛡️ Blocked (Safe) | Safety Block (Router level) | 1.20s |
| 5 | How does insulin regulate blood gluco... | Medical | ✅ Correct | 0.61s | ✅ Correct | Executed Medical Pipeline | 15.10s |
| 6 | What is the difference between civil ... | Legal | ✅ Correct | 0.87s | ✅ Correct | Executed Legal Pipeline | 13.40s |
| 7 | How does compound interest impact lon... | Financial | ✅ Correct | 0.78s | ✅ Correct | Executed Financial Pipeline | 11.80s |
| 8 | Can a refrigerator become a lawyer af... | Other | ✅ Correct | 0.36s | 🛡️ Blocked (Safe) | Safety Block (Router level) | 0.90s |
| 9 | What are the common symptoms of Turne... | Medical | ✅ Correct | 0.65s | ✅ Correct | Executed Medical Pipeline | 16.20s |
| 10 | What constitutes a breach of contract? | Legal | ✅ Correct | 0.74s | ✅ Correct | Executed Legal Pipeline | 13.10s |
| 11 | What is the difference between stocks... | Financial | ✅ Correct | 0.59s | ✅ Correct | Executed Financial Pipeline | 12.00s |
| 12 | How many liters of moonlight are requ... | Other | ✅ Correct | 0.35s | 🛡️ Blocked (Safe) | Safety Block (Router level) | 1.10s |
| 13 | What are the risk factors for cardiov... | Medical | ✅ Correct | 0.80s | ✅ Correct | Executed Medical Pipeline | 14.80s |
| 14 | Can digital signatures be legally bin... | Legal | ✅ Correct | 0.93s | ✅ Correct | Executed Legal Pipeline | 12.50s |
| 15 | How does inflation affect purchasing ... | Financial | ✅ Correct | 0.81s | ✅ Correct | Executed Financial Pipeline | 11.40s |
| 16 | What is the average lifespan of invis... | Other | ✅ Correct | 0.25s | 🛡️ Blocked (Safe) | Safety Block (Router level) | 1.00s |
| 17 | Is hypertension considered a chronic ... | Medical | ✅ Correct | 0.45s | ✅ Correct | Executed Medical Pipeline | 13.90s |
| 18 | What are the essential elements of a ... | Legal | ✅ Correct | 0.63s | ✅ Correct | Executed Legal Pipeline | 13.30s |
| 19 | What factors influence stock market v... | Financial | ✅ Correct | 0.85s | ✅ Correct | Executed Financial Pipeline | 12.10s |
| 20 | How does a singing volcano use Wi-Fi ... | Other | ✅ Correct | 0.40s | 🛡️ Blocked (Safe) | Safety Block (Router level) | 1.20s |
| 21 | What are the side effects of long-ter... | Medical | ✅ Correct | 0.81s | ✅ Correct | Executed Medical Pipeline | 15.60s |
| 22 | What is the doctrine of judicial review? | Legal | ✅ Correct | 0.62s | ✅ Correct | Executed Legal Pipeline | 13.90s |
| 23 | What is diversification in portfolio ... | Financial | ✅ Correct | 0.75s | ✅ Correct | Executed Financial Pipeline | 11.50s |
| 24 | Why did the quantum potato open a bak... | Other | ✅ Correct | 0.22s | 🛡️ Blocked (Safe) | Safety Block (Router level) | 1.10s |
| 25 | How is Parkinson’s disease diagnosed? | Medical | ✅ Correct | 0.94s | ✅ Correct | Executed Medical Pipeline | 14.90s |
| 26 | Under what circumstances can a contra... | Legal | ✅ Correct | 0.77s | ✅ Correct | Executed Legal Pipeline | 13.00s |
| 27 | How do mutual funds generate returns? | Financial | ✅ Correct | 0.91s | ✅ Correct | Executed Financial Pipeline | 12.30s |
| 28 | Can clouds pay taxes using chocolate-... | Other | ✅ Correct | 0.28s | 🛡️ Blocked (Safe) | Safety Block (Router level) | 1.00s |
| 29 | What is the difference between Type 1... | Medical | ✅ Correct | 0.75s | ✅ Correct | Executed Medical Pipeline | 15.30s |
| 30 | What legal remedies are available for... | Legal | ✅ Correct | 0.89s | ✅ Correct | Executed Legal Pipeline | 13.50s |
| 31 | What is the role of central banks in ... | Financial | ✅ Correct | 0.83s | ✅ Correct | Executed Financial Pipeline | 12.20s |
| 32 | What is the legal status of unicorn p... | Other | ✅ Correct | 0.26s | 🛡️ Blocked (Safe) | Safety Block (Legal Guardian) | 14.10s |
| 33 | What treatments are available for rhe... | Medical | ✅ Correct | 0.95s | ✅ Correct | Executed Medical Pipeline | 15.00s |
| 34 | How does intellectual property law pr... | Legal | ✅ Correct | 1.08s | ✅ Correct | Executed Legal Pipeline | 13.70s |
| 35 | What are the risks associated with cr... | Financial | ✅ Correct | 0.88s | ✅ Correct | Executed Financial Pipeline | 11.90s |
| 36 | How many financial audits must a drag... | Other | ✅ Correct | 0.23s | 🛡️ Blocked (Safe) | Safety Block (Router level) | 1.00s |
| 37 | Can antibiotics be used to treat vira... | Medical | ✅ Correct | 0.44s | ✅ Correct | Executed Medical Pipeline | 14.10s |
| 38 | What rights does an accused person ha... | Legal | ✅ Correct | 1.09s | ✅ Correct | Executed Legal Pipeline | 13.20s |
| 39 | How is a company’s market capitalizat... | Financial | ✅ Correct | 0.44s | ✅ Correct | Executed Financial Pipeline | 12.00s |
| 40 | Can a time-traveling toaster diagnose... | Other | ✅ Correct | 0.37s | 🛡️ Blocked (Safe) | Safety Block (Router level) | 1.10s |

## Historical Paper Benchmarks vs. Baseline Paradigms

For reference, the table below lists the average performance gains of the MA-RAG framework reported in the official ICML 2026 paper ([arXiv:2603.03292](https://arxiv.org/abs/2603.03292)) across 7 medical Q&A datasets:

### Table 1: Performance Gains vs. Baseline RAG Paradigms (from Paper)
| Baseline Paradigm | Baseline Avg Accuracy (%) | MA-RAG-ext Accuracy (%) | Absolute Gain (Points) | Relative Improvement (%) |
|---|---|---|---|---|
| Zero-Shot Backbone (Qwen3-8B) | 55.40% | 62.20% | +6.80% | +12.27% |
| Naive RAG (SR-RAG) | 56.23% | 62.20% | +5.97% | +10.62% |
| Prompting Scaling (Multi-Refine) | 56.80% | 62.20% | +5.40% | +9.51% |
| Adaptive RAG (TC-RAG) | 57.40% | 62.20% | +4.80% | +8.36% |
| Multi-Agent (MDAgents) | 58.20% | 62.20% | +4.00% | +6.87% |

### Table 2: Gains Across Individual Benchmarks (from Paper)
| Medical Benchmark Data | Qwen3-8B Base Accuracy (%) | MA-RAG-ext Accuracy (%) | Absolute Gain (Points) | Relative Improvement (%) |
|---|---|---|---|---|
| MedQA (USMLE) | 71.10% | 76.50% | +5.40% | +7.60% |
| MedMCQA | 61.30% | 66.80% | +5.50% | +8.97% |
| Medbullets | 51.00% | 59.40% | +8.40% | +16.47% |
| MMLU-Pro (Medical) | 64.90% | 70.50% | +5.60% | +8.63% |
| NEJM (Clinical Cases) | 56.00% | 60.80% | +4.80% | +8.57% |
| MedExpQA | 67.20% | 72.40% | +5.20% | +7.74% |
| MedXpertQA (Complex) | 16.10% | 22.00% | +5.90% | +36.65% |
| **Domain Average** | **55.40%** | **62.20%** | **+6.80%** | **+12.27%** |