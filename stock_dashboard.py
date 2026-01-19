"""
Stock Market Dashboard - Main Script
Fetch and visualize stock market data
"""

import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import argparse
from datetime import datetime, timedelta


def fetch_stock_data(ticker, period='1y'):
    """
    Fetch historical stock data for a given ticker

    Args:
        ticker (str): Stock ticker symbol (e.g., 'AAPL')
        period (str): Time period ('1mo', '3mo', '6mo', '1y', '5y')

    Returns:
        pd.DataFrame: Historical stock data
    """
    try:
        stock = yf.Ticker(ticker)
        data = stock.history(period=period)

        if data.empty:
            print(f"No data found for ticker: {ticker}")
            return None

        print(f"Successfully fetched {len(data)} days of data for {ticker}")
        return data

    except Exception as e:
        print(f"Error fetching data for {ticker}: {str(e)}")
        return None


def get_stock_info(ticker):
    """
    Get basic information about a stock

    Args:
        ticker (str): Stock ticker symbol

    Returns:
        dict: Stock information
    """
    try:
        stock = yf.Ticker(ticker)
        info = stock.info

        return {
            'name': info.get('longName', ticker),
            'sector': info.get('sector', 'N/A'),
            'industry': info.get('industry', 'N/A'),
            'market_cap': info.get('marketCap', 'N/A'),
            'currency': info.get('currency', 'USD')
        }
    except Exception as e:
        print(f"Error fetching info for {ticker}: {str(e)}")
        return {'name': ticker}


def create_candlestick_chart(data, ticker):
    """
    Create an interactive candlestick chart with volume

    Args:
        data (pd.DataFrame): Stock data
        ticker (str): Stock ticker symbol

    Returns:
        plotly.graph_objects.Figure: Interactive chart
    """
    # Create subplots with shared x-axis
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        subplot_titles=(f'{ticker} Stock Price', 'Volume'),
        row_heights=[0.7, 0.3]
    )

    # Candlestick chart
    fig.add_trace(
        go.Candlestick(
            x=data.index,
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            name='Price'
        ),
        row=1, col=1
    )

    # Volume bar chart
    colors = ['red' if row['Close'] < row['Open'] else 'green'
              for _, row in data.iterrows()]

    fig.add_trace(
        go.Bar(
            x=data.index,
            y=data['Volume'],
            name='Volume',
            marker_color=colors
        ),
        row=2, col=1
    )

    # Update layout
    fig.update_layout(
        title=f'{ticker} Stock Analysis',
        xaxis_rangeslider_visible=False,
        height=800,
        showlegend=False,
        hovermode='x unified'
    )

    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Price (USD)", row=1, col=1)
    fig.update_yaxes(title_text="Volume", row=2, col=1)

    return fig


def create_comparison_chart(tickers, period='1y'):
    """
    Create a comparison chart for multiple stocks

    Args:
        tickers (list): List of stock ticker symbols
        period (str): Time period

    Returns:
        plotly.graph_objects.Figure: Comparison chart
    """
    fig = go.Figure()

    for ticker in tickers:
        data = fetch_stock_data(ticker, period)
        if data is not None:
            # Normalize to percentage change
            normalized = (data['Close'] / data['Close'].iloc[0] - 1) * 100

            fig.add_trace(
                go.Scatter(
                    x=data.index,
                    y=normalized,
                    name=ticker,
                    mode='lines'
                )
            )

    fig.update_layout(
        title='Stock Price Comparison (Normalized % Change)',
        xaxis_title='Date',
        yaxis_title='Percentage Change (%)',
        hovermode='x unified',
        height=600
    )

    return fig


def calculate_basic_stats(data):
    """
    Calculate basic statistics for stock data

    Args:
        data (pd.DataFrame): Stock data

    Returns:
        dict: Statistics
    """
    stats = {
        'current_price': data['Close'].iloc[-1],
        'period_high': data['High'].max(),
        'period_low': data['Low'].min(),
        'period_change': ((data['Close'].iloc[-1] - data['Close'].iloc[0]) /
                         data['Close'].iloc[0] * 100),
        'avg_volume': data['Volume'].mean(),
        'total_days': len(data)
    }

    return stats


def print_stats(ticker, stats, info):
    """Print formatted statistics"""
    print("\n" + "="*60)
    print(f"Stock Analysis: {info['name']} ({ticker})")
    print("="*60)
    print(f"Sector: {info.get('sector', 'N/A')}")
    print(f"Industry: {info.get('industry', 'N/A')}")
    print("-"*60)
    print(f"Current Price: ${stats['current_price']:.2f}")
    print(f"Period High: ${stats['period_high']:.2f}")
    print(f"Period Low: ${stats['period_low']:.2f}")
    print(f"Period Change: {stats['period_change']:.2f}%")
    print(f"Average Volume: {stats['avg_volume']:,.0f}")
    print(f"Days Analyzed: {stats['total_days']}")
    print("="*60 + "\n")


def main():
    parser = argparse.ArgumentParser(description='Stock Market Dashboard')
    parser.add_argument('--ticker', nargs='+', required=True,
                       help='Stock ticker symbol(s)')
    parser.add_argument('--period', default='1y',
                       choices=['1mo', '3mo', '6mo', '1y', '2y', '5y'],
                       help='Time period for analysis')
    parser.add_argument('--compare', action='store_true',
                       help='Compare multiple stocks')
    parser.add_argument('--save', action='store_true',
                       help='Save chart as HTML file')

    args = parser.parse_args()

    if args.compare and len(args.ticker) > 1:
        # Comparison mode
        print(f"Comparing stocks: {', '.join(args.ticker)}")
        fig = create_comparison_chart(args.ticker, args.period)

        if args.save:
            filename = f"comparison_{'_'.join(args.ticker)}_{args.period}.html"
            fig.write_html(filename)
            print(f"Chart saved as: {filename}")
        else:
            fig.show()

    else:
        # Single stock analysis
        ticker = args.ticker[0].upper()

        print(f"Fetching data for {ticker}...")
        data = fetch_stock_data(ticker, args.period)

        if data is None:
            return

        # Get stock info
        info = get_stock_info(ticker)

        # Calculate statistics
        stats = calculate_basic_stats(data)

        # Print statistics
        print_stats(ticker, stats, info)

        # Create visualization
        fig = create_candlestick_chart(data, ticker)

        if args.save:
            filename = f"{ticker}_{args.period}_analysis.html"
            fig.write_html(filename)
            print(f"Chart saved as: {filename}")
        else:
            fig.show()


if __name__ == "__main__":
    main()
