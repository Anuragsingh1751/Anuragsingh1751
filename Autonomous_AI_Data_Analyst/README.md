## Live Demo

[Open Autonomous AI Data Analyst](https://autonomous-ai-data-analyst-anurag.streamlit.app/)

# Autonomous AI Data Analyst

An Agentic AI-powered platform for automated data analysis, visualization and predictive insights.

## Current status

**Module 1:** CSV/Excel upload, dataset preview, data profiling, missing-value summary, duplicate-row count and numeric summary.

AI orchestration, local LLM integration, natural-language querying, predictive modelling and report generation are planned modules and are not yet implemented.

## Setup (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m streamlit run app.py
```

## Project structure

- `app.py`: Streamlit user interface
- `src/data_profiler.py`: deterministic dataset profiling functions
- `data/sample_sales.csv`: sample data for testing
- `tests/`: automated tests (to be added)

## Safety

Only upload datasets you are authorized to use. Do not upload identifiable student, customer, patient or other sensitive personal data to public repositories. Never commit API keys, passwords or `.env` files.

## Roadmap

1. Dataset upload and profiling
2. Cleaning recommendations and user-approved cleaning
3. Natural-language question interface
4. Controlled Python/SQL analytical tools
5. Agent orchestration and local LLM
6. Charts, predictive analytics and report generation
7. Validation, testing and documentation
