# ARES — AI Reliability Evaluation & Stress-Testing Framework

ARES is an end-to-end AI evaluation framework designed to stress-test AI models under ambiguous, incomplete, and multi-step reasoning scenarios. It generates scenarios, runs models, evaluates behavior, and produces datasets for improving model reliability.

## Features
- Scenario generation (ambiguity, missing info, multi-step reasoning, constraint conflicts)
- Real LLM integration using HuggingFace models
- Rule-based evaluation (PASS / FAIL / PARTIAL)
- Dataset creation (CSV & JSON)
- Metrics and plots for analysis
- Fully reproducible in Google Colab

## Usage
1. Open `notebooks/ares_colab.ipynb` in Google Colab
2. Run all cells
3. Download datasets from `datasets/`

## Tech Stack
- Python
- HuggingFace Transformers
- Pandas
- Matplotlib
- Google Colab

## License
MIT License
