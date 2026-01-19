# Stock Market Dashboard

A data science project for visualizing and analyzing stock market data with interactive charts and dashboards.

## Project Overview

This project fetches historical stock market data and creates interactive visualizations to help understand stock price trends, trading volumes, and market patterns. It's designed as a beginner-friendly data science project to learn data fetching, cleaning, and visualization techniques.

## Features

- Fetch historical stock data using Yahoo Finance API
- Interactive price charts with candlestick patterns
- Volume analysis and trends
- Multiple stock comparison
- Time range selection (1 month, 3 months, 6 months, 1 year, 5 years)
- Export visualizations as images

## Technologies Used

- **Python 3.8+**
- **yfinance**: For fetching stock market data
- **pandas**: Data manipulation and analysis
- **plotly**: Interactive visualizations
- **matplotlib**: Additional plotting capabilities

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/stock-market-dashboard.git
cd stock-market-dashboard
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Stock Visualization

```bash
python stock_dashboard.py --ticker AAPL --period 1y
```

### Compare Multiple Stocks

```bash
python stock_dashboard.py --ticker AAPL GOOGL MSFT --period 6mo
```

### Run Interactive Dashboard

```bash
python dashboard_app.py
```

Then open your browser to `http://localhost:8050`

## Project Structure

```
stock-market-dashboard/
├── README.md
├── requirements.txt
├── .gitignore
├── stock_dashboard.py       # Main script for stock data fetching and visualization
├── dashboard_app.py          # Interactive Plotly Dash application
├── data/                     # Folder for cached stock data
└── notebooks/                # Jupyter notebooks for exploration
```

## Example Stocks to Try

- **AAPL** - Apple Inc.
- **GOOGL** - Alphabet Inc. (Google)
- **MSFT** - Microsoft Corporation
- **TSLA** - Tesla Inc.
- **AMZN** - Amazon.com Inc.
- **NVDA** - NVIDIA Corporation

## Future Enhancements

- [ ] Add moving averages (SMA, EMA)
- [ ] Include technical indicators (RSI, MACD)
- [ ] Add stock comparison features
- [ ] Implement portfolio tracking
- [ ] Add news sentiment analysis
- [ ] Create prediction models

## Contributing

This is a learning project, but suggestions and improvements are welcome! Feel free to fork and submit pull requests.

## License

MIT License - feel free to use this project for learning purposes.

## Acknowledgments

- Data provided by Yahoo Finance via yfinance library
- Inspired by the data science community

---

**Note**: This project is for educational purposes only. Not financial advice.
