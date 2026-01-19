# Quick Start Guide

## Setup (Already Done!)

Your virtual environment is already created and dependencies are installed.

## Commands to Use

### 1. Activate Virtual Environment
Every time you open a new terminal, activate the virtual environment first:

```bash
cd ~/stock-market-dashboard
source venv/bin/activate
```

You'll see `(venv)` appear in your terminal prompt.

### 2. Run the Command-Line Tool

**Analyze a single stock:**
```bash
python3 stock_dashboard.py --ticker AAPL --period 1y
```

**Compare multiple stocks:**
```bash
python3 stock_dashboard.py --ticker AAPL GOOGL MSFT --period 6mo --compare
```

**Save visualization as HTML:**
```bash
python3 stock_dashboard.py --ticker TSLA --period 1y --save
```

**Available periods:**
- `1mo` - 1 month
- `3mo` - 3 months
- `6mo` - 6 months
- `1y` - 1 year
- `2y` - 2 years
- `5y` - 5 years

### 3. Run the Interactive Web Dashboard

```bash
python3 dashboard_app.py
```

Then open your browser and go to: **http://localhost:8050**

Press `Ctrl+C` in the terminal to stop the dashboard.

### 4. Deactivate Virtual Environment

When you're done working:
```bash
deactivate
```

## Popular Stock Tickers to Try

- **AAPL** - Apple
- **GOOGL** - Google
- **MSFT** - Microsoft
- **TSLA** - Tesla
- **AMZN** - Amazon
- **NVDA** - NVIDIA
- **META** - Meta (Facebook)
- **NFLX** - Netflix

## Next Steps

1. Try running the command-line tool with different stocks
2. Launch the interactive dashboard
3. Explore the code in `stock_dashboard.py` and `dashboard_app.py`
4. Add your own features or analysis
5. Initialize Git and push to GitHub

## Troubleshooting

**If you get "command not found: python"**
- Use `python3` instead of `python`

**If the virtual environment isn't activated**
- You won't see `(venv)` in your prompt
- Run: `source venv/bin/activate`

**If you get module import errors**
- Make sure you activated the virtual environment
- Run: `source venv/bin/activate`
