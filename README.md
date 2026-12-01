# 🛡️ DeflectEdge 2.0
### Adaptive Hybrid AI Framework for Detecting and Mitigating Prompt Injection Attacks

**AICS Project | MSc Cybersecurity**

DeflectEdge 2.0 – An Adaptive Hybrid AI Framework for detecting and mitigating direct, indirect, and adversarial prompt injection attacks using Regex, TF-IDF, Logistic Regression, Behavioural Analysis, and DistilBERT with risk-based SAFE, REVIEW, and BLOCK decisions.

---

## 📌 1. Project Overview

DeflectEdge 2.0 is an AI-based cybersecurity framework designed to detect and mitigate prompt injection attacks targeting AI-powered systems and Large Language Models (LLMs).

It uses a hybrid detection approach combining Regex-based detection, Machine Learning, Behavioural Analysis, and Transformer-based analysis to identify malicious prompts while reducing false positives.

The framework classifies prompts into three security levels:

- 🟢 **SAFE** – Prompt appears legitimate.
- 🟡 **REVIEW** – Prompt contains suspicious characteristics and requires further inspection.
- 🔴 **BLOCK** – Prompt is identified as a potential attack.

---

## 🎯 2. Problem Statement

Prompt injection attacks manipulate AI systems through malicious instructions that attempt to override their intended behaviour.

Traditional detection approaches may fail to identify modified or sophisticated attacks and can incorrectly flag legitimate prompts as malicious.

DeflectEdge 2.0 addresses this challenge through a multi-layered detection framework that combines traditional security techniques with AI-based analysis.

---

## ⚙️ 3. Key Features

- Hybrid AI-based prompt injection detection.
- Regex-based malicious pattern detection.
- TF-IDF feature extraction.
- Logistic Regression classification.
- Behavioural jailbreak and instruction-hijacking analysis.
- Fine-tuned DistilBERT Transformer model.
- Three-level security classification: SAFE, REVIEW, BLOCK.
- Risk scoring and attack probability estimation.
- Detection reasons for improved interpretability.
- FastAPI backend integration.
- Streamlit-based interactive dashboard.
- Independent Transformer advisory analysis.

---

## 🏗️ 4. System Architecture

The framework follows this detection workflow:

1. User submits a prompt.
2. Input preprocessing and normalization.
3. Regex-based security checks.
4. TF-IDF + Logistic Regression analysis.
5. Behavioural analysis.
6. Independent DistilBERT Transformer prediction.
7. Hybrid Decision Engine combines detection signals.
8. Risk score and detection reasons are generated.
9. Final classification: SAFE, REVIEW, or BLOCK.

---

## 🧠 5. Methodology

| Component | Purpose |
|---|---|
| Regex | Detect known malicious patterns |
| TF-IDF | Convert text into numerical features |
| Logistic Regression | Classify prompts and estimate attack probability |
| Behavioural Analysis | Identify suspicious jailbreak behaviour |
| DistilBERT | Provide independent Transformer-based prediction |
| Hybrid Engine | Generate final security classification |
| Risk Scoring | Estimate the severity of suspicious prompts |

---

## 📊 6. Dataset

**Dataset:** Prompt Injection Dataset  
**Source:** Hugging Face – `cyberec/Prompt-injection-dataset`

Dataset distribution:

| Split | Total | Benign | Attack |
|---|---:|---:|---:|
| Training | 4,391 | 1,741 | 2,650 |
| Validation | 941 | 407 | 534 |
| Testing | 942 | 390 | 552 |
| **Total** | **6,274** | **2,538** | **3,736** |

Labels:
- 0 – Benign prompts
- 1 – Malicious / attack prompts

The dataset is divided into training, validation, and testing subsets to evaluate model performance on unseen samples.

---

## 📈 7. Model Evaluation Results

### TF-IDF + Logistic Regression

| Metric | Validation Result |
|---|---:|
| Accuracy | 94.79% |
| Attack Precision | 94.01% |
| Attack Recall | 97.00% |
| F1-Score | 95.48% |

### DistilBERT Transformer

| Metric | Test Result |
|---|---:|
| Accuracy | 96.50% |
| Attack Precision | 96.59% |
| Attack Recall | 97.46% |
| F1-Score | 97.02% |

**Note:** Logistic Regression results are from validation evaluation, whereas DistilBERT results are from test evaluation. These metrics should not be treated as a direct like-for-like comparison.

---

## 💡 8. Novelty and Key Contributions

- **Adaptive Hybrid Detection:** Combines multiple detection techniques in one framework.
- **Three-Level Classification:** Introduces SAFE, REVIEW, and BLOCK decisions.
- **Independent Transformer Advisory:** Adds DistilBERT analysis without overriding the primary Hybrid Engine decision.
- **Risk-Based Analysis:** Generates risk scores and detection explanations.
- **False-Positive-Aware Design:** Uses multiple detection signals and a REVIEW category.
- **Integrated Security Dashboard:** Provides an interactive interface for prompt scanning and analysis.

---

## 🛠️ 9. Technology Stack

- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **Deep Learning:** PyTorch, Transformers
- **NLP:** TF-IDF
- **Transformer Model:** DistilBERT
- **Backend:** FastAPI
- **Dashboard:** Streamlit
- **Dataset:** Hugging Face

---

## 🚀 10. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/nutanrai7710-boop/DeflectEdge-2.0.git
```

### Step 2: Navigate to the Project

```bash
cd DeflectEdge-2.0
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the Backend

Navigate to the backend directory:

```bash
cd backend
```

Run FastAPI:

```bash
uvicorn main:app --reload
```

Backend API documentation:

```text
http://127.0.0.1:8000/docs
```

### Step 6: Run the Dashboard

Run the Streamlit dashboard using the actual dashboard entry-point file:

```bash
streamlit run path/to/dashboard.py
```

*Replace the dashboard path with the actual file location in the repository.*

---

## 🔬 11. Future Scope

- Improve detection against evolving adversarial prompt injection attacks.
- Expand and diversify the training dataset.
- Evaluate performance on additional unseen attack categories.
- Optimize detection speed and resource utilization.
- Explore real-time integration with LLM applications.
- Improve robustness against indirect prompt injection.

---

## 👩‍💻 12. Project Information

**Project Name:** DeflectEdge 2.0  
**Developed By:** Nutan Rai  
**Enrollment Number:** 2601033002041  
**Course:** MSc Cybersecurity  
**Institution:** National Forensic Sciences University (NFSU), Gandhinagar  
**Project Category:** Artificial Intelligence and Cybersecurity (AICS)

---

## 🔗 13. GitHub Repository

**Repository:** [DeflectEdge 2.0](https://github.com/nutanrai7710-boop/DeflectEdge-2.0)

---

## 📜 Disclaimer

This project is developed for academic and cybersecurity research purposes. Detection results are probabilistic and should not be considered a guarantee that every prompt injection attack will be identified.

---

**DeflectEdge 2.0 – Detect. Analyse. Defend.**
