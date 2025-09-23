Generative AI Financial Assistant

A modular Streamlit app that fetches stock data with yfinance, analyzes risk, optimizes a portfolio, and generates AI-driven financial summaries via OpenAI or Hugging Face.

## Features
- Stock Data Fetcher: enter ticker and date range
- Financial Report Generator: prompt-based summaries with LLMs
- Portfolio Optimizer: allocation suggestion with PyPortfolioOpt (fallback to inverse-vol)
- Risk Analysis & Insights: volatility, Sharpe ratio, comparisons
- Visualizations with Plotly
- Export AI report as PDF

## Tech Stack
- Python, Streamlit
- yfinance, pandas, numpy
- plotly (charts)
- PyPortfolioOpt (optional)
- OpenAI or Hugging Face Inference API (optional)
- reportlab for PDF

## Project Structure
```
frontend/
  app.py
backend/
  modules/
    data_fetcher.py
    analysis.py
    ai_generator.py
    optimizer.py
    report.py
requirements.txt
```

## Setup
1. Create and activate a virtual environment
```bash
python -m venv .venv
. .venv/bin/activate  # (Windows PowerShell) .venv\Scripts\Activate.ps1
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Optional: set API keys (for AI summaries)
- OpenAI: set `OPENAI_API_KEY`
- Hugging Face: set `HUGGINGFACE_API_KEY` and optionally `HUGGINGFACE_MODEL`

On Windows PowerShell:
```powershell
$env:OPENAI_API_KEY = "sk-..."
$env:HUGGINGFACE_API_KEY = "hf_..."
```

## Run Locally
```bash
streamlit run frontend/app.py
```

## Example Usage
- Try ticker: `AAPL` or `TSLA`
- Prompt: `Summarize Tesla’s performance in 2024`

## Notes
- If PyPortfolioOpt is unavailable or fails, the optimizer falls back to inverse-volatility weights.
- If LLM APIs are not configured, the app falls back to an offline templated summary.

## License
MIT


