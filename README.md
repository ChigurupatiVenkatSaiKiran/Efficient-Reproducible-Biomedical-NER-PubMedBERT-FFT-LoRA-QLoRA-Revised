<div align="center">

<img src="assets/title.svg" alt="Biomedical NER with PubMedBERT: Full Fine-Tuning vs LoRA vs QLoRA" width="900"/>

# 🧬 Efficient and Reproducible Biomedical Named Entity Recognition: A Comparative Evaluation of Full Fine-Tuning, LoRA, and QLoRA Using PubMedBERT

### *Does LoRA really beat full fine-tuning when labeled data is small, or was the comparison unfair?*

<br/>

[![Open in Spaces](https://huggingface.co/datasets/huggingface/badges/resolve/main/open-in-hf-spaces-xl-dark.svg)](https://huggingface.co/spaces/Venkatsaikiran/pubmedbert-ner-full-lora-qlora-demo)
[![Model on Hugging Face](https://huggingface.co/datasets/huggingface/badges/resolve/main/model-on-hf-xl-dark.svg)](https://huggingface.co/Venkatsaikiran/pubmedbert-ner-full-lora-qlora)

### 🌟 [Try the Live Demo on Hugging Face Spaces](https://huggingface.co/spaces/Venkatsaikiran/pubmedbert-ner-full-lora-qlora-demo) 🚀

**Type a biomedical sentence and see its chemicals and diseases marked. It runs in your browser, with no installation and no GPU.**

👉 **Live demo:** [huggingface.co/spaces/Venkatsaikiran/pubmedbert-ner-full-lora-qlora-demo](https://huggingface.co/spaces/Venkatsaikiran/pubmedbert-ner-full-lora-qlora-demo)

📦 **Trained models:** [huggingface.co/Venkatsaikiran/pubmedbert-ner-full-lora-qlora](https://huggingface.co/Venkatsaikiran/pubmedbert-ner-full-lora-qlora)

<br/>

[![Notebook](https://img.shields.io/badge/NOTEBOOK-Executed_Code-F37626?style=for-the-badge&logo=jupyter&logoColor=white)](code/experiments_executed.ipynb)
[![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.7.1-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)](https://pytorch.org)
[![Transformers](https://img.shields.io/badge/Transformers-5.3.0-8B5CF6?style=for-the-badge)](https://github.com/huggingface/transformers)
[![PEFT](https://img.shields.io/badge/PEFT-0.18.1-00A651?style=for-the-badge)](https://github.com/huggingface/peft)
[![bitsandbytes](https://img.shields.io/badge/bitsandbytes-4--bit_NF4-8A2BE2?style=for-the-badge)](https://github.com/bitsandbytes-foundation/bitsandbytes)

![Runs](https://img.shields.io/badge/Training_Runs-249-6366F1?style=flat-square)
![Corpora](https://img.shields.io/badge/Corpora-BC5CDR_%7C_NCBI--disease-0EA5E9?style=flat-square)
![Seeds](https://img.shields.io/badge/Seeds-5_per_main_setting-22C55E?style=flat-square)
![F1](https://img.shields.io/badge/BC5CDR_Test_F1-0.9034-blueviolet?style=flat-square)
![Memory](https://img.shields.io/badge/QLoRA_Peak_Memory-0.51_GB-orange?style=flat-square)
[![Cite](https://img.shields.io/badge/Cite-CITATION.cff-informational?style=flat-square)](CITATION.cff)

<br/>

| 👤 Author | 🎓 Programme | 📅 Academic Year | 🆔 Registration Number |
|:---:|:---:|:---:|:---:|
| **Chigurupati Venkat Sai Kiran** | M.Tech CSE (AI & ML) | 2025-27 | **25MAI1006** |

**Co-author:** Dr. Sujatha M · School of Computer Science and Engineering, Vellore Institute of Technology, Chennai, India

<br/>

| 🤗 [Trained Models](https://huggingface.co/Venkatsaikiran/pubmedbert-ner-full-lora-qlora) | 📓 [Experiment Notebook](code/experiments_executed.ipynb) | 📊 [Result Tables](tables) | 🗂️ [All 249 Run Records](run_records) | ✅ [Verification Script](scripts/verify_results.py) |
|:---:|:---:|:---:|:---:|:---:|

</div>

---

## ⚡ Key Benchmark Findings

<div align="center">

| Metric | 🔵 Full Fine-Tuning | 🟠 LoRA | 🟢 QLoRA |
|:---|:---:|:---:|:---:|
| **Test F1, all 5,228 BC5CDR sentences** | **0.9034** 🏆 | 0.9003 | 0.8994 |
| **Test F1, only 500 sentences** | 0.8599 | **0.8616** 🏆 | 0.8527 |
| **Test F1, NCBI-disease, all sentences** | 0.8732 | **0.8791** 🏆 | 0.8749 |
| **Trained parameters** | 108.90 M | **5.31 M** | **5.31 M** |
| **Peak training memory** | 2.24 GB | 0.81 GB | **0.51 GB** 🏆 |
| **Time per optimizer step** | **0.64 s** 🏆 | 0.96 s | 1.37 s |
| **Checkpoint size** | 436 MB | **22 MB** | **22 MB** |

<sub>F1 values are means over five seeds. 🏆 marks the best value in a row and does not mean a statistically significant difference.</sub>

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/finding-dark.svg">
  <img src="assets/finding-light.svg" width="100%" alt="Test F1 on BC5CDR with 500 training sentences. With 64 steps and untuned learning rates LoRA leads full fine-tuning by 0.120. With 320 steps and tuned rates the lead is 0.002 and not significant.">
</picture>

> **🔑 Key Takeaway:** The large low-data advantage of LoRA came from under-training. With 500 sentences, a four-epoch schedule stops after only 64 optimizer steps, and LoRA leads by **0.120 F1**. With a tuned learning rate and 320 steps on the same sentences and seeds, full fine-tuning rises from **0.706 to 0.860** and the lead shrinks to **0.002** (Holm-corrected p = 1.000). The lasting benefit of the adapters is **memory**: LoRA needs 64% less and QLoRA 77% less than full fine-tuning.

---

## 📋 Table of Contents

- [⚡ Key Benchmark Findings](#-key-benchmark-findings)
- [💡 Why This Matters](#-why-this-matters)
- [🔬 What Was Built: The 249-Run Study](#-what-was-built-the-249-run-study)
- [🧭 Pipeline Architecture](#-pipeline-architecture)
- [📚 Datasets: BC5CDR and NCBI-disease](#-datasets-bc5cdr-and-ncbi-disease)
- [🧠 The Three Methods](#-the-three-methods)
- [📈 Comprehensive Experimental Results](#-comprehensive-experimental-results)
  - [1. Headline Test Set Results](#1-headline-test-set-results)
  - [2. Results for All Data Sizes](#2-results-for-all-data-sizes)
  - [3. Effect of the Training Schedule](#3-effect-of-the-training-schedule)
  - [4. Statistical Tests](#4-statistical-tests)
  - [5. Results by Entity Type](#5-results-by-entity-type)
  - [6. Training Cost](#6-training-cost)
  - [7. Inference Cost and Storage](#7-inference-cost-and-storage)
  - [8. Large Encoder: BiomedBERT-large](#8-large-encoder-biomedbert-large)
  - [9. Training Dynamics](#9-training-dynamics)
  - [10. Robustness Checks](#10-robustness-checks)
  - [11. Individual Run Results](#11-individual-run-results)
- [🎯 Which Method Should You Use?](#-which-method-should-you-use)
- [🌐 Live Demo and Trained Models](#-live-demo-and-trained-models)
- [🚀 Quick Start](#-quick-start)
- [📁 Repository Structure](#-repository-structure)
- [🧰 Tech Stack](#-tech-stack)
- [📏 Evaluation Methodology](#-evaluation-methodology)
- [🚧 Limitations](#-limitations)
- [📜 Citation](#-citation)
- [👤 Author and Contact](#-author-and-contact)

---

## 💡 Why This Matters

Biomedical text is full of chemical and disease names, and finding them is the first step for literature search, drug safety studies, and knowledge graphs. Many labs that need such a model have two problems: **few labeled sentences** and **a small GPU**.

LoRA and QLoRA are often recommended for both. This project tests that advice with four questions:

> **Q1 (Accuracy):** How close do LoRA and QLoRA come to full fine-tuning at each training size?
>
> **Q2 (Low data):** Is the advantage of adapters on small training sets real, or does it come from the training schedule?
>
> **Q3 (Cost):** What do the methods cost in memory, training time, latency, and storage?
>
> **Q4 (Large model):** What changes when the encoder no longer fits in GPU memory?

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Example sentence: Lithium, a chemical, can cause nephrogenic diabetes insipidus, a disease, in some patients. The study has 249 recorded training runs, 2 corpora, 5 seeds per main configuration, and one 4 GB laptop GPU.">
</picture>

---

## 🔬 What Was Built: The 249-Run Study

The core of the study is a controlled grid in which all three methods get the same sentences, the same seeds, and the same number of scheduled steps:

```
BC5CDR         3 methods  ×  4 data sizes (500 · 1,000 · 3,000 · 5,228)  ×  5 seeds  =  60 runs
NCBI-disease   3 methods  ×  2 data sizes (500 · 5,433)                  ×  5 seeds  =  30 runs
```

The other runs tune the learning rates and check how far the result can be trusted:

| Name in the Files | Experiment | Corpus | Runs |
|:---|:---|:---:|---:|
| `lr_sweep` | Learning-rate sweep on validation data, seed 42 | both | 72 |
| `main` | Step-matched protocol, five seeds | BC5CDR | 60 |
| `main` | Step-matched protocol, five seeds | NCBI-disease | 30 |
| `orig` | Short schedule with untuned learning rates | BC5CDR | 30 |
| `smallval` | Checkpoints selected on only 500 validation sentences | BC5CDR | 15 |
| `ls005` | Label smoothing of 0.05 | BC5CDR | 18 |
| `large` | BiomedBERT-large with 334 M parameters | BC5CDR | 19 |
| `timing500` | Full fine-tuning repeated for clean run times | BC5CDR | 5 |
| | **Total** | | **249** |

---

## 🧭 Pipeline Architecture

### System Architecture Diagram

<div align="center">
<img src="figures/fig_pipeline.png" alt="Experimental design: sentence-split corpora, pre-processing, PubMedBERT-base, three adaptation methods, and evaluation, with the experiment phases below" width="100%"/>
<br/><sub><i>Fig. 1: Experimental design. The three methods share the backbone, the data subsets, the seeds, the numeric precision, and the evaluation code.</i></sub>
</div>

<br/>

### Pipeline Flowchart

```mermaid
flowchart TD
    A["📦 Two Corpora<br/>BC5CDR · NCBI-disease"] --> B["🧹 Preprocessing<br/>BIO labels · WordPiece tokens · 128-token limit"]
    B --> C["🔀 Same Subsets for All Methods<br/>500 · 1,000 · 3,000 · all sentences"]
    C --> D["🎯 Learning-Rate Sweep<br/>validation data only · 72 runs"]
    D --> E["🔵 Full Fine-Tuning<br/>108.90 M trained parameters"]
    D --> F["🟠 LoRA, r = 32<br/>5.31 M trained parameters"]
    D --> G["🟢 QLoRA, r = 32<br/>5.31 M trained · 4-bit NF4 backbone"]
    E --> H["🏋️ Step-Matched Training<br/>at least 320 scheduled steps · 5 seeds · 90 runs"]
    F --> H
    G --> H
    H --> I["📏 Strict Evaluation<br/>entity-level F1 · paired tests · error analysis"]
    H --> J["⏱️ Cost Benchmark<br/>memory · step time · latency · storage"]
    I --> K["🤗 Trained Models and Live Demo<br/>Hugging Face"]
    J --> K

    style A fill:#FAECE7,stroke:#993C1D,color:#711113
    style B fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style C fill:#FFF8E1,stroke:#F57F17,color:#7A3E00
    style D fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style E fill:#E6F1FB,stroke:#185FA5,color:#0C447C
    style F fill:#FAEEDA,stroke:#854F0B,color:#633806
    style G fill:#EAF3DE,stroke:#3B6D11,color:#173404
    style H fill:#FCE4EC,stroke:#C62828,color:#8E1B1B
    style I fill:#EEEDFE,stroke:#534AB7,color:#3C3489
    style J fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style K fill:#E3F2FD,stroke:#1976D2,color:#0D47A1
```

---

## 📚 Datasets: BC5CDR and NCBI-disease

| Corpus | Training | Validation | Test | Gold Entities in Test | Entity Types |
|:---|:---:|:---:|:---:|:---:|:---|
| **[BC5CDR](https://huggingface.co/datasets/tner/bc5cdr)** | 5,228 | 5,330 | 5,865 | 9,809 | Chemical · Disease |
| **[NCBI-disease](https://huggingface.co/datasets/ncbi/ncbi_disease)** | 5,433 | 924 | 941 | 960 | Disease |

**How each split is used:** the training split is sampled to 500, 1,000, 3,000, or all sentences. The validation split selects the learning rate and the checkpoint. The test split is used only for the final scores.

**Example sentence with its labels:**

```
Lithium      can   cause   nephrogenic   diabetes    insipidus   in   some   patients   .
B-Chemical   O     O       B-Disease     I-Disease   I-Disease   O    O      O          O
```

---

## 🧠 The Three Methods

| Feature | 🔵 Full Fine-Tuning | 🟠 LoRA | 🟢 QLoRA |
|:---|:---:|:---:|:---:|
| **What is trained** | All weights | Adapters and classifier | Adapters and classifier |
| **Trained parameters** | 108.90 M | 5.31 M (4.9%) | 5.31 M (4.9%) |
| **Backbone during training** | Updated | Frozen | Frozen, stored in 4-bit NF4 |
| **Adapter settings** | none | r = 32, α = 64, dropout 0.05 | r = 32, α = 64, dropout 0.05 |
| **Target layers** | all | query, key, value, dense | query, key, value, dense |
| **Precision** | bfloat16 | bfloat16 | bfloat16 |

**LoRA** keeps the pretrained weight matrix $W$ frozen and learns a low-rank update:

$$W' = W + \frac{\alpha}{r} B A, \qquad r = 32, \quad \alpha = 64$$

**QLoRA** uses the same adapters, but stores the frozen backbone in 4-bit NF4 with double quantization. A QLoRA run stops with an error unless every target layer is really stored in 4 bits, so no run can silently fall back to normal LoRA.

### Training Configuration

| Setting | Value |
|:---|:---|
| **Base model** | [`microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract`](https://huggingface.co/microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract) |
| **Large model** | [`microsoft/BiomedNLP-BiomedBERT-large-uncased-abstract`](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-large-uncased-abstract) |
| **Training budget** | At least 320 scheduled optimizer steps and at least four epochs, with eight validation checks and early stopping |
| **Batch size** | 16 with two accumulation steps (effective 32) |
| **Optimizer** | AdamW, weight decay 0.01, cosine schedule, 6% warm-up |
| **Maximum length** | 128 tokens; words beyond the limit still count in the scores |
| **Seeds** | 42, 123, 2024, 7, 99 |

**Selected learning rates** (chosen on validation data with seed 42):

| Corpus | N | Full Fine-Tuning | LoRA | QLoRA |
|:---|---:|:---:|:---:|:---:|
| BC5CDR | 500 | `5e-5` | `1e-3` | `1e-4` |
| BC5CDR | 1,000 | `1e-4` | `1e-3` | `3e-4` |
| BC5CDR | 3,000 | `1e-4` | `1e-3` | `1e-3` |
| BC5CDR | all&nbsp;5,228 | `5e-5` | `1e-3` | `3e-4` |
| NCBI-disease | 500 | `1e-4` | `3e-4` | `1e-3` |
| NCBI-disease | all&nbsp;5,433 | `5e-5` | `3e-4` | `3e-4` |

<details>
<summary><b>📋 Click to expand: validation F1 of the full learning-rate sweep (72 runs)</b></summary>

<br/>

| Corpus | N | Full 1e-5 | Full 2e-5 | Full 5e-5 | Full 1e-4 | Full 2e-4 | LoRA 1e-4 | LoRA 3e-4 | LoRA 1e-3 | LoRA 3e-3 | QLoRA 1e-4 | QLoRA 3e-4 | QLoRA 1e-3 | QLoRA 2e-3 |
|:---|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| BC5CDR | 500 | 0.8415 | 0.8531 | **0.8630** | 0.8590 | · | 0.8589 | 0.8647 | **0.8698** | 0.5202 | **0.8590** | 0.8554 | unstable | · |
| BC5CDR | 1,000 | 0.8607 | 0.8735 | 0.8891 | **0.8908** | 0.8861 | 0.8755 | 0.8845 | **0.8869** | unstable | 0.8705 | **0.8837** | 0.8772 | · |
| BC5CDR | 3,000 | 0.8819 | 0.8956 | 0.9043 | **0.9053** | 0.9036 | 0.8881 | 0.9010 | **0.9011** | unstable | 0.8848 | 0.8965 | **0.8997** | unstable |
| BC5CDR | all&nbsp;5,228 | 0.8980 | 0.9063 | **0.9125** | 0.9093 | · | 0.9013 | 0.9083 | **0.9115** | unstable | 0.8967 | **0.9085** | 0.4080 | · |
| NCBI-disease | 500 | 0.7681 | 0.7726 | 0.7767 | **0.7915** | 0.7842 | 0.7753 | **0.8055** | 0.7826 | 0.3680 | 0.7731 | 0.7933 | **0.8075** | 0.7489 |
| NCBI-disease | all&nbsp;5,433 | 0.8546 | 0.8682 | **0.8793** | 0.8667 | 0.8670 | 0.8527 | **0.8804** | 0.8792 | unstable | 0.8612 | **0.8861** | 0.8748 | · |

Selected rates are in bold. A dot means the rate was not tried. *unstable* means that the rate was too high, training diverged, and no correct entity was found (validation F1 of zero). These rates were not selected.

</details>

<div align="center">
<img src="figures/fig_lr_sensitivity.png" alt="Validation F1 on BC5CDR against the learning rate for four training sizes" width="100%"/>
<br/><sub><i>Fig. 2: Validation F1 on BC5CDR by learning rate (seed 42). Stars mark the selected rates and crosses mark rates that were too high for stable training and were not selected.</i></sub>
</div>

---

## 📈 Comprehensive Experimental Results

All scores are **strict entity-level** values on the held-out test sets. An entity counts only if its type and both boundaries are correct. Unless stated otherwise, values are **mean ± standard deviation over five seeds**.

### 1. Headline Test Set Results

All 5,228 BC5CDR training sentences:

| Method | Test F1 | Precision | Recall | Token Acc. | Val. F1 | LR |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| 🔵&nbsp;**Full&nbsp;FT** | **0.9034&nbsp;±&nbsp;0.0017**&nbsp;🏆 | 0.8984 | 0.9085 | 0.9796 | 0.9134 | `5e-5` |
| 🟠&nbsp;**LoRA** | 0.9003&nbsp;±&nbsp;0.0021 | 0.8915 | 0.9093 | 0.9788 | 0.9101 | `1e-3` |
| 🟢&nbsp;**QLoRA** | 0.8994&nbsp;±&nbsp;0.0010 | 0.8891 | 0.9100 | 0.9780 | 0.9094 | `3e-4` |

> The three methods are within 0.004 F1 of each other. *Full FT* means full fine-tuning and *LR* the learning rate. The difference between QLoRA and full fine-tuning is small but significant (p = 0.035 after Holm correction).

### 2. Results for All Data Sizes

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/accuracy-dark.svg">
  <img src="assets/accuracy-light.svg" width="100%" alt="Mean test F1 with 95% confidence intervals by training size on BC5CDR and NCBI-disease. The three methods stay close at every size.">
</picture>

| Corpus | Training Sentences | 🔵 Full Fine-Tuning | 🟠 LoRA | 🟢 QLoRA |
|:---|---:|:---:|:---:|:---:|
| BC5CDR | 500 | 0.8599&nbsp;±&nbsp;0.0059 | **0.8616&nbsp;±&nbsp;0.0044** | 0.8527&nbsp;±&nbsp;0.0035 |
| BC5CDR | 1,000 | **0.8802&nbsp;±&nbsp;0.0055** | **0.8802&nbsp;±&nbsp;0.0052** | 0.8762&nbsp;±&nbsp;0.0050 |
| BC5CDR | 3,000 | **0.8971&nbsp;±&nbsp;0.0031** | 0.8941&nbsp;±&nbsp;0.0024 | 0.8923&nbsp;±&nbsp;0.0039 |
| BC5CDR | all&nbsp;5,228 | **0.9034&nbsp;±&nbsp;0.0017** | 0.9003&nbsp;±&nbsp;0.0021 | 0.8994&nbsp;±&nbsp;0.0010 |
| NCBI-disease | 500 | **0.8261&nbsp;±&nbsp;0.0142** | 0.8247&nbsp;±&nbsp;0.0088 | 0.8192&nbsp;±&nbsp;0.0196 |
| NCBI-disease | all&nbsp;5,433 | 0.8732&nbsp;±&nbsp;0.0106 | **0.8791&nbsp;±&nbsp;0.0030** | 0.8749&nbsp;±&nbsp;0.0069 |

Bold marks the highest mean in a row.

<details>
<summary><b>📋 Click to expand: precision, recall, accuracy, and confidence intervals</b></summary>

<br/>

| Corpus | N | Method | Learning Rate | Test F1 | 95% CI | Precision | Recall | Token Acc. | Val. F1 |
|:---|---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| BC5CDR | 500 | Full Fine-Tuning | `5e-5` | 0.8599 | [0.8526, 0.8672] | 0.8545 | 0.8655 | 0.9721 | 0.8709 |
| BC5CDR | 500 | LoRA | `1e-3` | 0.8616 | [0.8562, 0.8671] | 0.8598 | 0.8637 | 0.9718 | 0.8724 |
| BC5CDR | 500 | QLoRA | `1e-4` | 0.8527 | [0.8484, 0.8571] | 0.8417 | 0.8641 | 0.9700 | 0.8645 |
| BC5CDR | 1,000 | Full Fine-Tuning | `1e-4` | 0.8802 | [0.8734, 0.8870] | 0.8749 | 0.8858 | 0.9753 | 0.8920 |
| BC5CDR | 1,000 | LoRA | `1e-3` | 0.8802 | [0.8737, 0.8867] | 0.8739 | 0.8868 | 0.9755 | 0.8918 |
| BC5CDR | 1,000 | QLoRA | `3e-4` | 0.8762 | [0.8700, 0.8823] | 0.8728 | 0.8798 | 0.9749 | 0.8867 |
| BC5CDR | 3,000 | Full Fine-Tuning | `1e-4` | 0.8971 | [0.8933, 0.9010] | 0.8919 | 0.9025 | 0.9785 | 0.9072 |
| BC5CDR | 3,000 | LoRA | `1e-3` | 0.8941 | [0.8912, 0.8971] | 0.8851 | 0.9034 | 0.9770 | 0.9047 |
| BC5CDR | 3,000 | QLoRA | `1e-3` | 0.8923 | [0.8874, 0.8971] | 0.8843 | 0.9004 | 0.9773 | 0.9034 |
| BC5CDR | all&nbsp;5,228 | Full Fine-Tuning | `5e-5` | 0.9034 | [0.9013, 0.9055] | 0.8984 | 0.9085 | 0.9796 | 0.9134 |
| BC5CDR | all&nbsp;5,228 | LoRA | `1e-3` | 0.9003 | [0.8977, 0.9030] | 0.8915 | 0.9093 | 0.9788 | 0.9101 |
| BC5CDR | all&nbsp;5,228 | QLoRA | `3e-4` | 0.8994 | [0.8982, 0.9007] | 0.8891 | 0.9100 | 0.9780 | 0.9094 |
| NCBI-disease | 500 | Full Fine-Tuning | `1e-4` | 0.8261 | [0.8084, 0.8438] | 0.8244 | 0.8290 | 0.9797 | 0.8002 |
| NCBI-disease | 500 | LoRA | `3e-4` | 0.8247 | [0.8138, 0.8356] | 0.8239 | 0.8260 | 0.9797 | 0.8109 |
| NCBI-disease | 500 | QLoRA | `1e-3` | 0.8192 | [0.7948, 0.8435] | 0.8094 | 0.8302 | 0.9787 | 0.8030 |
| NCBI-disease | all&nbsp;5,433 | Full Fine-Tuning | `5e-5` | 0.8732 | [0.8600, 0.8864] | 0.8676 | 0.8790 | 0.9851 | 0.8771 |
| NCBI-disease | all&nbsp;5,433 | LoRA | `3e-4` | 0.8791 | [0.8754, 0.8828] | 0.8679 | 0.8906 | 0.9861 | 0.8802 |
| NCBI-disease | all&nbsp;5,433 | QLoRA | `3e-4` | 0.8749 | [0.8663, 0.8835] | 0.8615 | 0.8890 | 0.9850 | 0.8778 |

</details>

### 3. Effect of the Training Schedule

This is the main result of the study. Both schedules use the same sentences and seeds. The short schedule has four epochs with untuned learning rates, which gives 64 steps for 500 sentences and 128 steps for 1,000. The step-matched schedule has 320 steps with tuned rates.

| N | Method | Short Schedule F1 | Lead over Full FT | Step-Matched F1 | Lead over Full FT |
|---:|:---|:---:|:---:|:---:|:---:|
| 500 | 🔵&nbsp;Full&nbsp;FT | 0.7060&nbsp;±&nbsp;0.0265 | baseline | 0.8599&nbsp;±&nbsp;0.0059 | baseline |
| 500 | 🟠&nbsp;LoRA | 0.8262&nbsp;±&nbsp;0.0143 | **+0.1202** | 0.8616&nbsp;±&nbsp;0.0044 | **+0.0018** |
| 500 | 🟢&nbsp;QLoRA | 0.8045&nbsp;±&nbsp;0.0327 | **+0.0985** | 0.8527&nbsp;±&nbsp;0.0035 | **−0.0071** |
| 1,000 | 🔵&nbsp;Full&nbsp;FT | 0.8421&nbsp;±&nbsp;0.0075 | baseline | 0.8802&nbsp;±&nbsp;0.0055 | baseline |
| 1,000 | 🟠&nbsp;LoRA | 0.8689&nbsp;±&nbsp;0.0043 | **+0.0268** | 0.8802&nbsp;±&nbsp;0.0052 | **0.0000** |
| 1,000 | 🟢&nbsp;QLoRA | 0.8671&nbsp;±&nbsp;0.0049 | **+0.0250** | 0.8762&nbsp;±&nbsp;0.0050 | **−0.0041** |

> With the short schedule, LoRA looks much better on small data. With enough steps, the lead is gone. For full fine-tuning with 500 sentences, about 94% of the gain in validation F1 comes from the additional steps and only 6% from the tuned learning rate (seed 42).

### 4. Statistical Tests

Each row compares an adapter method with full fine-tuning at the same five seeds. The p-values are corrected with Holm's method within each block, and ✅ marks a significant difference (p < 0.05).

| Corpus | N | Comparison | Mean F1 Difference | 95% CI | p (t-test) | p (Holm) |
|:---|---:|:---|:---:|:---:|:---:|:---:|
| BC5CDR | 500 | LoRA&nbsp;−&nbsp;Full&nbsp;FT | +0.0018 | [−0.0077,&nbsp;+0.0112] | 0.630 | 1.000 |
| BC5CDR | 500 | QLoRA&nbsp;−&nbsp;Full&nbsp;FT | −0.0071 | [−0.0124,&nbsp;−0.0019] | 0.019 | 0.134 |
| BC5CDR | 1,000 | LoRA&nbsp;−&nbsp;Full&nbsp;FT | 0.0000 | [−0.0064,&nbsp;+0.0064] | 0.997 | 1.000 |
| BC5CDR | 1,000 | QLoRA&nbsp;−&nbsp;Full&nbsp;FT | −0.0041 | [−0.0083,&nbsp;+0.0002] | 0.056 | 0.338 |
| BC5CDR | 3,000 | LoRA&nbsp;−&nbsp;Full&nbsp;FT | −0.0030 | [−0.0082,&nbsp;+0.0022] | 0.183 | 0.550 |
| BC5CDR | 3,000 | QLoRA&nbsp;−&nbsp;Full&nbsp;FT | −0.0049 | [−0.0115,&nbsp;+0.0018] | 0.111 | 0.446 |
| BC5CDR | all&nbsp;5,228 | LoRA&nbsp;−&nbsp;Full&nbsp;FT | −0.0030 | [−0.0062,&nbsp;+0.0002] | 0.060 | 0.338 |
| BC5CDR | all&nbsp;5,228 | QLoRA&nbsp;−&nbsp;Full&nbsp;FT | −0.0040 | [−0.0058,&nbsp;−0.0021] | 0.004 | **0.035**&nbsp;✅ |
| NCBI-disease | 500 | LoRA&nbsp;−&nbsp;Full&nbsp;FT | −0.0014 | [−0.0165,&nbsp;+0.0137] | 0.809 | 1.000 |
| NCBI-disease | 500 | QLoRA&nbsp;−&nbsp;Full&nbsp;FT | −0.0069 | [−0.0349,&nbsp;+0.0211] | 0.530 | 1.000 |
| NCBI-disease | all&nbsp;5,433 | LoRA&nbsp;−&nbsp;Full&nbsp;FT | +0.0059 | [−0.0089,&nbsp;+0.0207] | 0.331 | 1.000 |
| NCBI-disease | all&nbsp;5,433 | QLoRA&nbsp;−&nbsp;Full&nbsp;FT | +0.0017 | [−0.0171,&nbsp;+0.0205] | 0.813 | 1.000 |
| BC5CDR (large encoder) | all&nbsp;5,228 | LoRA&nbsp;−&nbsp;Full&nbsp;FT | −0.0039 | [−0.0072,&nbsp;−0.0007] | 0.029 | **0.029**&nbsp;✅ |
| BC5CDR (large encoder) | all&nbsp;5,228 | QLoRA&nbsp;−&nbsp;Full&nbsp;FT | −0.0029 | [−0.0043,&nbsp;−0.0015] | 0.004 | **0.009**&nbsp;✅ |

<div align="center">
<img src="figures/fig_forest.png" alt="Paired test F1 differences from full fine-tuning with 95% confidence intervals" width="100%"/>
<br/><sub><i>Fig. 3: Paired differences from full fine-tuning with 95% confidence intervals. Filled markers show the step-matched protocol and open markers the short schedule.</i></sub>
</div>

### 5. Results by Entity Type

| Corpus | Entity | Method | Precision | Recall | F1-Score | Gold Mentions |
|:---|:---|:---|:---:|:---:|:---:|:---:|
| BC5CDR | 💊&nbsp;Chemical | Full&nbsp;FT | 0.9366 | 0.9453 | 0.9409&nbsp;±&nbsp;0.0019 | 5,385 |
| BC5CDR | 💊&nbsp;Chemical | LoRA | 0.9336 | 0.9442 | 0.9388&nbsp;±&nbsp;0.0015 | 5,385 |
| BC5CDR | 💊&nbsp;Chemical | QLoRA | 0.9309 | 0.9455 | 0.9381&nbsp;±&nbsp;0.0010 | 5,385 |
| BC5CDR | 🩺&nbsp;Disease | Full&nbsp;FT | 0.8521 | 0.8637 | 0.8578&nbsp;±&nbsp;0.0025 | 4,424 |
| BC5CDR | 🩺&nbsp;Disease | LoRA | 0.8413 | 0.8670 | 0.8539&nbsp;±&nbsp;0.0040 | 4,424 |
| BC5CDR | 🩺&nbsp;Disease | QLoRA | 0.8392 | 0.8667 | 0.8527&nbsp;±&nbsp;0.0019 | 4,424 |
| NCBI-disease | 🩺&nbsp;Disease | Full&nbsp;FT | 0.8676 | 0.8790 | 0.8732&nbsp;±&nbsp;0.0106 | 960 |
| NCBI-disease | 🩺&nbsp;Disease | LoRA | 0.8679 | 0.8906 | 0.8791&nbsp;±&nbsp;0.0030 | 960 |
| NCBI-disease | 🩺&nbsp;Disease | QLoRA | 0.8615 | 0.8890 | 0.8749&nbsp;±&nbsp;0.0069 | 960 |

<div align="center">
<img src="figures/fig_errors.png" alt="F1 by entity type and number of errors by category" width="100%"/>
<br/><sub><i>Fig. 4: F1 by entity type and mean number of errors per run on BC5CDR with full training data.</i></sub>
</div>

> **Why are diseases harder?** Their boundaries are difficult to mark. With full fine-tuning, 54% of the unmatched disease mentions were found with the wrong span, against 21% for chemicals. Abbreviations are not the reason, because they make up only 11% of the missed disease mentions. The three methods also fail largely on the same mentions.

### 6. Training Cost

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cost-dark.svg">
  <img src="assets/cost-light.svg" width="100%" alt="Peak training memory and training time. Base encoder: 2.24, 0.81, and 0.51 GB and 10, 14, and 20 minutes for full fine-tuning, LoRA, and QLoRA. Large encoder: 6.71, 2.03, and 0.96 GB and 181, 35, and 46 minutes. The GPU has 4.29 GB.">
</picture>

| PubMedBERT-base | 🔵 Full Fine-Tuning | 🟠 LoRA | 🟢 QLoRA |
|:---|:---:|:---:|:---:|
| **Peak allocated memory** | 2.24 GB | 0.81 GB (−64%) | **0.51 GB (−77%)** 🏆 |
| **Peak reserved memory** | 2.39 GB | 0.86 GB (−64%) | **0.66 GB (−72%)** 🏆 |
| **Time per optimizer step** | **0.64 s** 🏆 | 0.96 s (1.50×) | 1.37 s (2.13×) |
| **Time per step, repeated benchmark** | **0.57 s** 🏆 | 0.76 s (1.34×) | 0.99 s (1.76×) |
| **Full BC5CDR training run** | **10.0 min** 🏆 | 14.3 min | 20.0 min |

> Training fewer parameters does not make training faster on the base model, because every step still passes through the whole encoder.

### 7. Inference Cost and Storage

| Variant | Latency per Sentence | Latency, Repeated Benchmark | Sentences per Second (batch 32) | Checkpoint | Peak Memory |
|:---|:---:|:---:|:---:|:---:|:---:|
| 🔵 **Full Fine-Tuning** | **36.1 ms** 🏆 | **27.9 ms** 🏆 | **547** 🏆 | 436 MB | 0.74 GB |
| 🟠 **LoRA, unmerged** | 106.5 ms | 70.1 ms | 261 | **22 MB** | 0.59 GB |
| 🟠 **LoRA, merged** | 46.1 ms | 30.8 ms | 461 | **22 MB** | 0.53 GB |
| 🟢 **QLoRA** | 167.8 ms | 116.4 ms | 151 | **22 MB** | **0.43 GB** 🏆 |

An adapter checkpoint also needs the shared base model.

### 8. Large Encoder: BiomedBERT-large

| Method | Test F1 (5 seeds) | Precision | Recall | Trained Parameters | Peak Memory | Training Time |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|
| 🔵&nbsp;**Full&nbsp;FT** | **0.9054&nbsp;±&nbsp;0.0017** 🏆 | 0.8982 | 0.9128 | 334.10 M | 6.71 GB | 181 min |
| 🟠&nbsp;**LoRA** | 0.9015&nbsp;±&nbsp;0.0014 | 0.8938 | 0.9093 | 14.16 M | 2.03 GB | 35 min 🏆 |
| 🟢&nbsp;**QLoRA** | 0.9025&nbsp;±&nbsp;0.0007 | 0.8953 | 0.9098 | 14.16 M | 0.96 GB 🏆 | 46 min |

> This is where the adapters matter most. Full fine-tuning needs more memory than the 4.29 GB of the GPU and finished only because the Windows driver moved the excess into system memory. LoRA trains about **5 times faster** here and QLoRA about **4 times faster**. Both lose a little accuracy: 0.0039 F1 for LoRA (p = 0.029) and 0.0029 F1 for QLoRA (p = 0.009).

### 9. Training Dynamics

<div align="center">
<img src="figures/fig_dynamics.png" alt="Validation F1 and training loss by optimizer step for 500 and all training sentences" width="100%"/>
<br/><sub><i>Fig. 5: Validation F1 and training loss on BC5CDR. With 500 sentences, validation F1 still rises steeply during the first 100 steps, but the short schedule stops after 64.</i></sub>
</div>

### 10. Robustness Checks

| Setting | N | Seeds | Full&nbsp;FT | LoRA | QLoRA |
|:---|---:|:---:|:---:|:---:|:---:|
| All 5,330 validation sentences | 500 | 5 | 0.8599&nbsp;±&nbsp;0.0059 | 0.8616&nbsp;±&nbsp;0.0044 | 0.8527&nbsp;±&nbsp;0.0035 |
| Only 500 validation sentences | 500 | 5 | 0.8587&nbsp;±&nbsp;0.0062 | 0.8647&nbsp;±&nbsp;0.0028 | 0.8523&nbsp;±&nbsp;0.0032 |
| No label smoothing | 500 | 3 | 0.8584&nbsp;±&nbsp;0.0070 | 0.8595&nbsp;±&nbsp;0.0046 | 0.8506&nbsp;±&nbsp;0.0028 |
| Label smoothing 0.05 | 500 | 3 | 0.8602&nbsp;±&nbsp;0.0077 | 0.8666&nbsp;±&nbsp;0.0041 | 0.8516&nbsp;±&nbsp;0.0017 |
| No label smoothing | all&nbsp;5,228 | 3 | 0.9035&nbsp;±&nbsp;0.0019 | 0.8998&nbsp;±&nbsp;0.0020 | 0.8990&nbsp;±&nbsp;0.0011 |
| Label smoothing 0.05 | all&nbsp;5,228 | 3 | 0.9034&nbsp;±&nbsp;0.0024 | 0.9027&nbsp;±&nbsp;0.0016 | 0.8988&nbsp;±&nbsp;0.0006 |

> A small validation set or label smoothing does not change the conclusion. Rows to be compared use the same seeds.

### 11. Individual Run Results

<details>
<summary><b>📋 Click to expand: all 90 runs of the step-matched protocol</b></summary>

<br/>

| Corpus | N | Seed | Full F1 | Full P | Full R | LoRA F1 | LoRA P | LoRA R | QLoRA F1 | QLoRA P | QLoRA R |
|:---|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| BC5CDR | 500 | 42 | 0.8506 | 0.8615 | 0.8400 | 0.8630 | 0.8611 | 0.8648 | 0.8473 | 0.8328 | 0.8624 |
| BC5CDR | 500 | 123 | 0.8605 | 0.8454 | 0.8760 | 0.8543 | 0.8693 | 0.8397 | 0.8523 | 0.8320 | 0.8737 |
| BC5CDR | 500 | 2024 | 0.8643 | 0.8582 | 0.8704 | 0.8614 | 0.8604 | 0.8624 | 0.8522 | 0.8496 | 0.8549 |
| BC5CDR | 500 | 7 | 0.8585 | 0.8586 | 0.8583 | 0.8654 | 0.8581 | 0.8728 | 0.8561 | 0.8493 | 0.8631 |
| BC5CDR | 500 | 99 | 0.8655 | 0.8488 | 0.8828 | 0.8642 | 0.8499 | 0.8790 | 0.8555 | 0.8449 | 0.8664 |
| BC5CDR | 1,000 | 42 | 0.8734 | 0.8646 | 0.8824 | 0.8715 | 0.8598 | 0.8835 | 0.8679 | 0.8508 | 0.8858 |
| BC5CDR | 1,000 | 123 | 0.8754 | 0.8776 | 0.8733 | 0.8841 | 0.8739 | 0.8945 | 0.8760 | 0.8853 | 0.8669 |
| BC5CDR | 1,000 | 2024 | 0.8833 | 0.8758 | 0.8910 | 0.8794 | 0.8785 | 0.8803 | 0.8785 | 0.8691 | 0.8882 |
| BC5CDR | 1,000 | 7 | 0.8832 | 0.8829 | 0.8835 | 0.8837 | 0.8876 | 0.8799 | 0.8810 | 0.8784 | 0.8837 |
| BC5CDR | 1,000 | 99 | 0.8859 | 0.8735 | 0.8987 | 0.8825 | 0.8696 | 0.8957 | 0.8774 | 0.8805 | 0.8743 |
| BC5CDR | 3,000 | 42 | 0.8948 | 0.8963 | 0.8933 | 0.8920 | 0.8770 | 0.9075 | 0.8899 | 0.8793 | 0.9007 |
| BC5CDR | 3,000 | 123 | 0.9014 | 0.8978 | 0.9051 | 0.8956 | 0.8866 | 0.9048 | 0.8949 | 0.8855 | 0.9045 |
| BC5CDR | 3,000 | 2024 | 0.8983 | 0.8838 | 0.9132 | 0.8927 | 0.8821 | 0.9036 | 0.8908 | 0.8821 | 0.8997 |
| BC5CDR | 3,000 | 7 | 0.8977 | 0.8933 | 0.9022 | 0.8927 | 0.8867 | 0.8988 | 0.8881 | 0.8836 | 0.8926 |
| BC5CDR | 3,000 | 99 | 0.8935 | 0.8882 | 0.8989 | 0.8976 | 0.8928 | 0.9025 | 0.8977 | 0.8908 | 0.9047 |
| BC5CDR | all&nbsp;5,228 | 42 | 0.9017 | 0.9093 | 0.8942 | 0.8976 | 0.8855 | 0.9101 | 0.8978 | 0.8886 | 0.9072 |
| BC5CDR | all&nbsp;5,228 | 123 | 0.9054 | 0.8972 | 0.9138 | 0.9017 | 0.8959 | 0.9075 | 0.9000 | 0.8889 | 0.9113 |
| BC5CDR | all&nbsp;5,228 | 2024 | 0.9034 | 0.8943 | 0.9127 | 0.9001 | 0.8921 | 0.9083 | 0.8991 | 0.8876 | 0.9110 |
| BC5CDR | all&nbsp;5,228 | 7 | 0.9017 | 0.8927 | 0.9109 | 0.9031 | 0.8962 | 0.9101 | 0.9003 | 0.8893 | 0.9115 |
| BC5CDR | all&nbsp;5,228 | 99 | 0.9046 | 0.8984 | 0.9109 | 0.8992 | 0.8880 | 0.9107 | 0.8999 | 0.8912 | 0.9088 |
| NCBI-disease | 500 | 42 | 0.8246 | 0.7925 | 0.8594 | 0.8206 | 0.8102 | 0.8313 | 0.8298 | 0.8124 | 0.8479 |
| NCBI-disease | 500 | 123 | 0.8111 | 0.8339 | 0.7896 | 0.8235 | 0.8070 | 0.8406 | 0.8071 | 0.7632 | 0.8562 |
| NCBI-disease | 500 | 2024 | 0.8473 | 0.8395 | 0.8552 | 0.8389 | 0.8371 | 0.8406 | 0.8044 | 0.8099 | 0.7990 |
| NCBI-disease | 500 | 7 | 0.8158 | 0.8392 | 0.7937 | 0.8254 | 0.8237 | 0.8271 | 0.8058 | 0.8033 | 0.8083 |
| NCBI-disease | 500 | 99 | 0.8317 | 0.8171 | 0.8469 | 0.8153 | 0.8415 | 0.7906 | 0.8489 | 0.8584 | 0.8396 |
| NCBI-disease | all&nbsp;5,433 | 42 | 0.8751 | 0.8640 | 0.8865 | 0.8830 | 0.8736 | 0.8927 | 0.8767 | 0.8682 | 0.8854 |
| NCBI-disease | all&nbsp;5,433 | 123 | 0.8778 | 0.8654 | 0.8906 | 0.8753 | 0.8625 | 0.8885 | 0.8803 | 0.8683 | 0.8927 |
| NCBI-disease | all&nbsp;5,433 | 2024 | 0.8568 | 0.8627 | 0.8510 | 0.8809 | 0.8723 | 0.8896 | 0.8755 | 0.8687 | 0.8823 |
| NCBI-disease | all&nbsp;5,433 | 7 | 0.8855 | 0.8846 | 0.8865 | 0.8786 | 0.8610 | 0.8969 | 0.8630 | 0.8298 | 0.8990 |
| NCBI-disease | all&nbsp;5,433 | 99 | 0.8707 | 0.8614 | 0.8802 | 0.8776 | 0.8700 | 0.8854 | 0.8790 | 0.8727 | 0.8854 |

</details>

<details>
<summary><b>📋 Click to expand: all 30 runs of the short schedule</b></summary>

<br/>

| Corpus | N | Seed | Full F1 | Full P | Full R | LoRA F1 | LoRA P | LoRA R | QLoRA F1 | QLoRA P | QLoRA R |
|:---|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| BC5CDR | 500 | 42 | 0.7146 | 0.7271 | 0.7025 | 0.8021 | 0.7989 | 0.8054 | 0.7520 | 0.7224 | 0.7841 |
| BC5CDR | 500 | 123 | 0.7089 | 0.7385 | 0.6816 | 0.8340 | 0.8308 | 0.8373 | 0.8042 | 0.7834 | 0.8261 |
| BC5CDR | 500 | 2024 | 0.6889 | 0.6906 | 0.6871 | 0.8264 | 0.8352 | 0.8178 | 0.8389 | 0.8463 | 0.8317 |
| BC5CDR | 500 | 7 | 0.6741 | 0.7044 | 0.6462 | 0.8290 | 0.8345 | 0.8236 | 0.8226 | 0.8130 | 0.8325 |
| BC5CDR | 500 | 99 | 0.7435 | 0.7500 | 0.7372 | 0.8393 | 0.8335 | 0.8451 | 0.8049 | 0.7884 | 0.8221 |
| BC5CDR | 1,000 | 42 | 0.8308 | 0.8366 | 0.8252 | 0.8633 | 0.8552 | 0.8715 | 0.8593 | 0.8437 | 0.8754 |
| BC5CDR | 1,000 | 123 | 0.8419 | 0.8447 | 0.8390 | 0.8706 | 0.8863 | 0.8554 | 0.8690 | 0.8853 | 0.8532 |
| BC5CDR | 1,000 | 2024 | 0.8437 | 0.8488 | 0.8387 | 0.8654 | 0.8718 | 0.8590 | 0.8712 | 0.8745 | 0.8679 |
| BC5CDR | 1,000 | 7 | 0.8424 | 0.8496 | 0.8354 | 0.8720 | 0.8698 | 0.8743 | 0.8707 | 0.8697 | 0.8716 |
| BC5CDR | 1,000 | 99 | 0.8519 | 0.8483 | 0.8555 | 0.8732 | 0.8609 | 0.8859 | 0.8655 | 0.8592 | 0.8719 |

</details>

<details>
<summary><b>📋 Click to expand: the 15 main runs of the large encoder</b></summary>

<br/>

| Corpus | N | Seed | Full F1 | Full P | Full R | LoRA F1 | LoRA P | LoRA R | QLoRA F1 | QLoRA P | QLoRA R |
|:---|---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| BC5CDR | all&nbsp;5,228 | 42 | 0.9028 | 0.8918 | 0.9141 | 0.9029 | 0.8973 | 0.9086 | 0.9018 | 0.8959 | 0.9076 |
| BC5CDR | all&nbsp;5,228 | 123 | 0.9059 | 0.9009 | 0.9109 | 0.9031 | 0.8937 | 0.9127 | 0.9029 | 0.8966 | 0.9093 |
| BC5CDR | all&nbsp;5,228 | 2024 | 0.9055 | 0.8990 | 0.9120 | 0.9004 | 0.8951 | 0.9058 | 0.9025 | 0.8963 | 0.9088 |
| BC5CDR | all&nbsp;5,228 | 7 | 0.9074 | 0.9029 | 0.9120 | 0.9011 | 0.8910 | 0.9114 | 0.9035 | 0.8903 | 0.9171 |
| BC5CDR | all&nbsp;5,228 | 99 | 0.9055 | 0.8962 | 0.9150 | 0.8999 | 0.8921 | 0.9078 | 0.9019 | 0.8974 | 0.9064 |

</details>

The full record of every run, with curves, entity counts, time, and memory, is in [`run_records/`](run_records).

---

## 🎯 Which Method Should You Use?

| Your Situation | Suggestion | Why |
|:---|:---:|:---|
| The model fits in memory and you have one or few tasks | 🔵 **Full fine-tuning** | Fastest training and inference |
| You need many models for different tasks | 🟠 **LoRA** | 22 MB per task instead of 436 MB; merge it if latency matters |
| The model does not fit in GPU memory | 🟠 **LoRA** | 70% less memory on the large encoder and the shortest run time |
| Even LoRA does not fit, or the GPU is shared | 🟢 **QLoRA** | Lowest memory; tune the learning rate for each data size |
| You have few labeled sentences | **Any of the three** | Train long enough; the schedule matters more than the method |

---

## 🌐 Live Demo and Trained Models

| Resource | Link | What You Get |
|:---|:---|:---|
| 🚀 **Live demo** | [pubmedbert-ner-full-lora-qlora-demo](https://huggingface.co/spaces/Venkatsaikiran/pubmedbert-ner-full-lora-qlora-demo) | Marks chemicals and diseases in your own text, directly in the browser |
| 📦 **Trained models** | [pubmedbert-ner-full-lora-qlora](https://huggingface.co/Venkatsaikiran/pubmedbert-ner-full-lora-qlora) | One model per method, trained on all BC5CDR sentences with seed 42 |

The demo uses 8-bit copies of the models, so its output can differ slightly from the results reported here. It is for research only and not for clinical use.

### Use the Trained LoRA Model in Python

```python
import torch
from peft import PeftModel
from transformers import AutoModelForTokenClassification, AutoTokenizer

BASE = "microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract"
REPO = "Venkatsaikiran/pubmedbert-ner-full-lora-qlora"
LABELS = ["O", "B-Chemical", "B-Disease", "I-Disease", "I-Chemical"]

tokenizer = AutoTokenizer.from_pretrained(BASE)
model = AutoModelForTokenClassification.from_pretrained(BASE, num_labels=len(LABELS))
model = PeftModel.from_pretrained(model, REPO, subfolder="lora").eval()

text = "Cisplatin was stopped because the patient developed acute renal failure."
inputs = tokenizer(text, return_tensors="pt")
with torch.no_grad():
    predictions = model(**inputs).logits.argmax(-1)[0].tolist()

previous = None
for position, word in enumerate(inputs.word_ids()):
    if word is not None and word != previous:  # the first piece of each word carries its label
        start, end = inputs.word_to_chars(word)
        print(f"{text[start:end]:12} {LABELS[predictions[position]]}")
    previous = word
```

---

## 🚀 Quick Start

### Option 1: Check the Results Without a GPU

This takes a few seconds and needs only Python 3.8 or later. No packages have to be installed.

```bash
git clone https://github.com/ChigurupatiVenkatSaiKiran/Efficient-Reproducible-Biomedical-NER-PubMedBERT-FFT-LoRA-QLoRA-Revised.git
cd Efficient-Reproducible-Biomedical-NER-PubMedBERT-FFT-LoRA-QLoRA-Revised
python scripts/verify_results.py
```

The script recalculates the test F1 scores from their entity counts, redraws every training subset from its seed, checks the hash of the released notebook, and compares 27 mean scores with the paper.

### Option 2: Run the Experiments

You need an NVIDIA GPU that supports bfloat16.

```bash
# 1. Install PyTorch 2.7.1 for your CUDA version first, see https://pytorch.org/get-started/previous-versions/
# 2. Install the other packages
pip install -r requirements.txt
# 3. Open the notebook and run the cells in order
jupyter notebook code/experiments_executed.ipynb
```

The smoke test at the start shows whether all three methods work on your machine. The notebook downloads the corpora and models from Hugging Face and writes its results to `Results_v2/`. You can stop at any time, because finished runs are skipped when you start again.

> **Hardware used:** NVIDIA RTX 3050 laptop GPU with 4 GB, Windows 11, Python 3.13.9, CUDA 11.8. The recorded training time of all 249 runs adds up to about 64 hours.

---

## 📁 Repository Structure

```
Efficient-Reproducible-Biomedical-NER-PubMedBERT-FFT-LoRA-QLoRA-Revised/
│
├── 📄 README.md                          ← This page
├── 📎 CITATION.cff                       ← Citation data for GitHub
├── 📦 requirements.txt                   ← Package versions
├── 📝 CONTENTS.txt                       ← Notes on file names and the sampling rule
│
├── 📓 code/
│   └── experiments_executed.ipynb        ← One notebook with all experiments and their outputs
│
├── ✅ scripts/
│   └── verify_results.py                 ← Recomputes the main results without a GPU
│
├── 📊 tables/                            ← Aggregated results
│   ├── table_main_*.csv                  ← Test scores by corpus, size, and method
│   ├── table_paired_*.csv                ← Paired statistical tests
│   ├── table_per_class_*.csv             ← Chemical and Disease scores
│   ├── table_errors_*.csv                ← Error categories
│   ├── bench_*.csv                       ← Training and inference benchmarks
│   └── lr_selected.json                  ← Selected learning rates
│
├── 🔬 run_records/                       ← 249 JSON files, one for each training run
├── 🔢 subset_indices/                    ← Exact sentences of every training subset
│
├── 📋 all_runs.csv                       ← All scores with TP, FP, and FN
├── 📋 manifest_all_runs.csv              ← Checkpoints, hashes, and software versions
├── 📋 data_report_bc5cdr.json            ← Split sizes and truncation counts, BC5CDR
├── 📋 data_report_ncbi.json              ← Split sizes and truncation counts, NCBI-disease
├── 📋 provenance.json                    ← Model and data revisions, settings
│
├── 📈 figures/                           ← Figures of the study
└── 🎨 assets/                            ← Charts of this page, light and dark
```

<details>
<summary><b>📌 Click to expand: exact versions of models, data, and code</b></summary>

<br/>

| Item | Revision or Hash |
|:---|:---|
| **PubMedBERT-base** | `d673b8835373c6fa116d6d8006b33d48734e305d` |
| **BiomedBERT-large** | `f18ff5ec008285849e7c467b2618262b0def6238` |
| **BC5CDR**, Parquet conversion | `564118257f090b2592b7b1607ec60f40948acf1c` |
| **NCBI-disease**, Parquet conversion | `ddf78b541d0004431f0eee441e439b7881e6213d` |
| **Trained models** | `9a7ce4a3ef14c6ae0a310ab1a81b35d08bd7db92` |
| **Live demo** | `0bc05bc501996276003b0fd84055e0d2e4600b04` |
| **Notebook, released copy**, SHA-256 | `0d8ef5f2d2a1d65e974cdbab2d1a8f9002c76ffe5ddb163ebc0684cd2cb2ddd7` |
| **Main notebook file, as executed**, SHA-256 used in the manifest | `0e30f3f7120e552c09505b55ba8048ddf1d549305a0e7a1a4d54f3002b6c9abb` |

The released notebook joins the main file and a second file, which holds the repeated benchmark, the error analyses, and the 11 later runs. Headings, comments, messages, and paths were edited for the release. The computations and results are unchanged.

</details>

---

## 🧰 Tech Stack

<div align="center">
<img src="assets/stack.svg" alt="Python 3.13, PyTorch 2.7.1, Transformers 5.3.0, PEFT 0.18.1"/>
</div>

| Layer | Tools and Libraries |
|:---|:---|
| **Models** | PubMedBERT-base (109 M parameters) · BiomedBERT-large (334 M parameters) |
| **Deep learning** | `PyTorch 2.7.1` with CUDA 11.8 |
| **Fine-tuning** | `transformers 5.3.0` · `peft 0.18.1` · `accelerate 1.13.0` |
| **4-bit quantization** | `bitsandbytes 0.49.2` (NF4, double quantization) |
| **Data** | `datasets 5.2.0` |
| **Evaluation** | `seqeval 1.2.2` in strict mode |
| **Statistics** | `scipy` · `numpy 2.3.5` · `pandas` |
| **Figures** | `matplotlib` |

---

## 📏 Evaluation Methodology

| Aspect | Choice | Reason |
|:---|:---|:---|
| **Primary metric** | Strict entity-level F1 | Type and both boundaries must be correct |
| **Model selection** | Validation split only | Test scores never influence a choice |
| **Aggregation** | Mean and standard deviation over five seeds | One seed can point in either direction |
| **Significance** | Paired t-test with Holm correction | Methods share seeds and sentences, and several comparisons are made |
| **Second check** | Bootstrap over test sentences for each seed | Shows the uncertainty of the test set |
| **Cost** | Separate benchmark, run twice | Keeps the state of the machine from deciding the result |

---

## 🚧 Limitations

| Limitation | Details |
|:---|:---|
| **Five seeds** | A true gap of 0.003 F1 could go unnoticed. |
| **One GPU** | All times come from one laptop under Windows and will differ on other machines. |
| **Two corpora** | Both contain English PubMed abstracts. Clinical notes and full-text articles were not tested. |
| **Slow timing runs** | In the main grid, full fine-tuning runs with 500 sentences took 16.7 to 22.9 min because the machine was slowed. The repeated runs (`timing500`) took 4.5 to 6.9 min; use those for speed comparisons. |

---

## 📜 Citation

```bibtex
@misc{chigurupati_biomedical_ner,
  author       = {Chigurupati, Venkat Sai Kiran and {Sujatha M}},
  title        = {Efficient and Reproducible Biomedical Named Entity Recognition:
                  A Comparative Evaluation of Full Fine-Tuning, {LoRA}, and {QLoRA}
                  Using {PubMedBERT}},
  howpublished = {\url{https://github.com/ChigurupatiVenkatSaiKiran/Efficient-Reproducible-Biomedical-NER-PubMedBERT-FFT-LoRA-QLoRA-Revised}}
}
```

You can also use the **"Cite this repository"** button on GitHub, which reads [`CITATION.cff`](CITATION.cff).

This work builds on PubMedBERT, the BC5CDR and NCBI-disease corpora, and the open-source libraries listed above. The corpora and base models keep their own licenses.

---

## 👤 Author and Contact

<div align="center">

**Chigurupati Venkat Sai Kiran**

*M.Tech CSE (Specialization in AI & ML) · Registration No. 25MAI1006 · 2025-27*

*Vellore Institute of Technology, Chennai*

[![GitHub](https://img.shields.io/badge/GitHub-ChigurupatiVenkatSaiKiran-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/ChigurupatiVenkatSaiKiran)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/chigurupati-venkat-sai-kiran)
[![Hugging Face](https://img.shields.io/badge/🤗_Hugging_Face-Venkatsaikiran-FFD21E?style=for-the-badge)](https://huggingface.co/Venkatsaikiran)
[![Email](https://img.shields.io/badge/Email-Contact_Me-EA4335?style=for-the-badge)](mailto:chigurupativenkatsai@gmail.com)

</div>

### 🔗 First Version of This Project

The earlier 24-run study is in [its own repository](https://github.com/ChigurupatiVenkatSaiKiran/Efficient-Reproducible-Biomedical-NER-A-Comparative-Evaluation-FFT-LoRA-and-QLoRA-Using-PubMedBERT). Its results are replaced by the ones on this page.

---

<div align="center">

⭐ **Star this repo** if the results or the run records are useful to you

[![GitHub stars](https://img.shields.io/github/stars/ChigurupatiVenkatSaiKiran/Efficient-Reproducible-Biomedical-NER-PubMedBERT-FFT-LoRA-QLoRA-Revised?style=social)](https://github.com/ChigurupatiVenkatSaiKiran/Efficient-Reproducible-Biomedical-NER-PubMedBERT-FFT-LoRA-QLoRA-Revised)

<sub>Every number on this page comes from the files in this repository. Questions and problem reports are welcome in the <a href="../../issues">issues</a>.</sub>

</div>
