"""
Interactive Stock Market Dashboard using Plotly Dash
Run this script and open http://localhost:8050 in your browser
"""

import dash
from dash import dcc, html, Input, Output, State
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import yfinance as yf
from datetime import datetime, timedelta
import pandas as pd


# Initialize the Dash app
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# App layout
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H1("Stock Market Dashboard", className="text-center mb-4 mt-4"),
            html.Hr()
        ])
    ]),

    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Stock Ticker", className="card-title"),
                    dcc.Input(
                        id='ticker-input',
                        type='text',
                        placeholder='Enter ticker (e.g., AAPL)',
                        value='AAPL',
                        className="form-control mb-2"
                    ),
                    html.Small("Popular: AAPL, GOOGL, MSFT, TSLA, AMZN, NVDA",
                             className="text-muted")
                ])
            ], className="mb-3")
        ], width=6),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Time Period", className="card-title"),
                    dcc.Dropdown(
                        id='period-dropdown',
                        options=[
                            {'label': '1 Month', 'value': '1mo'},
                            {'label': '3 Months', 'value': '3mo'},
                            {'label': '6 Months', 'value': '6mo'},
                            {'label': '1 Year', 'value': '1y'},
                            {'label': '2 Years', 'value': '2y'},
                            {'label': '5 Years', 'value': '5y'}
                        ],
                        value='1y',
                        className="mb-2"
                    )
                ])
            ], className="mb-3")
        ], width=6)
    ]),

    dbc.Row([
        dbc.Col([
            dbc.Button("Update Dashboard", id="update-button",
                      color="primary", className="w-100 mb-3")
        ])
    ]),

    dbc.Row([
        dbc.Col([
            html.Div(id='stock-info', className="mb-3")
        ])
    ]),

    dbc.Row([
        dbc.Col([
            dcc.Loading(
                id="loading",
                type="default",
                children=[
                    dcc.Graph(id='stock-chart', config={'displayModeBar': True})
                ]
            )
        ])
    ]),

    dbc.Row([
        dbc.Col([
            html.Div(id='stats-cards', className="mt-3")
        ])
    ])

], fluid=True)


def fetch_stock_data(ticker, period):
    """Fetch stock data using yfinance"""
    try:
        stock = yf.Ticker(ticker)
        data = stock.history(period=period)
        info = stock.info

        if data.empty:
            return None, None

        return data, info
    except Exception as e:
        print(f"Error: {e}")
        return None, None


def create_stock_chart(data, ticker):
    """Create candlestick chart with volume"""
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        subplot_titles=(f'{ticker} Stock Price', 'Trading Volume'),
        row_heights=[0.7, 0.3]
    )

    # Candlestick
    fig.add_trace(
        go.Candlestick(
            x=data.index,
            open=data['Open'],
            high=data['High'],
            low=data['Low'],
            close=data['Close'],
            name='OHLC'
        ),
        row=1, col=1
    )

    # Volume bars
    colors = ['red' if close < open else 'green'
              for close, open in zip(data['Close'], data['Open'])]

    fig.add_trace(
        go.Bar(
            x=data.index,
            y=data['Volume'],
            marker_color=colors,
            name='Volume',
            showlegend=False
        ),
        row=2, col=1
    )

    fig.update_layout(
        height=700,
        xaxis_rangeslider_visible=False,
        hovermode='x unified',
        template='plotly_white'
    )

    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Price (USD)", row=1, col=1)
    fig.update_yaxes(title_text="Volume", row=2, col=1)

    return fig


def create_info_card(info):
    """Create stock information card"""
    name = info.get('longName', 'N/A')
    sector = info.get('sector', 'N/A')
    industry = info.get('industry', 'N/A')
    market_cap = info.get('marketCap', 0)

    if market_cap > 0:
        market_cap_str = f"${market_cap / 1e9:.2f}B"
    else:
        market_cap_str = "N/A"

    return dbc.Card([
        dbc.CardBody([
            html.H4(name, className="card-title"),
            html.P([
                html.Strong("Sector: "), sector, html.Br(),
                html.Strong("Industry: "), industry, html.Br(),
                html.Strong("Market Cap: "), market_cap_str
            ])
        ])
    ], color="light")


def create_stats_cards(data):
    """Create statistics cards"""
    current_price = data['Close'].iloc[-1]
    open_price = data['Open'].iloc[0]
    high = data['High'].max()
    low = data['Low'].min()
    change = ((current_price - open_price) / open_price) * 100
    avg_volume = data['Volume'].mean()

    change_color = "success" if change >= 0 else "danger"
    change_icon = "↑" if change >= 0 else "↓"

    return dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H6("Current Price", className="text-muted"),
                    html.H3(f"${current_price:.2f}")
                ])
            ])
        ], width=3),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H6("Period Change", className="text-muted"),
                    html.H3(f"{change_icon} {abs(change):.2f}%",
                           className=f"text-{change_color}")
                ])
            ])
        ], width=3),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H6("Period High", className="text-muted"),
                    html.H3(f"${high:.2f}")
                ])
            ])
        ], width=3),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H6("Period Low", className="text-muted"),
                    html.H3(f"${low:.2f}")
                ])
            ])
        ], width=3)
    ])


@app.callback(
    [Output('stock-chart', 'figure'),
     Output('stock-info', 'children'),
     Output('stats-cards', 'children')],
    [Input('update-button', 'n_clicks')],
    [State('ticker-input', 'value'),
     State('period-dropdown', 'value')]
)
def update_dashboard(n_clicks, ticker, period):
    """Update dashboard when button is clicked"""
    if not ticker:
        return go.Figure(), html.Div("Please enter a ticker symbol"), html.Div()

    ticker = ticker.upper().strip()
    data, info = fetch_stock_data(ticker, period)

    if data is None or info is None:
        error_msg = dbc.Alert(
            f"Unable to fetch data for {ticker}. Please check the ticker symbol.",
            color="danger"
        )
        return go.Figure(), error_msg, html.Div()

    # Create chart
    fig = create_stock_chart(data, ticker)

    # Create info card
    info_card = create_info_card(info)

    # Create stats cards
    stats = create_stats_cards(data)

    return fig, info_card, stats


if __name__ == '__main__':
    print("Starting Stock Market Dashboard...")
    print("Open your browser and navigate to: http://localhost:8050")
    app.run_server(debug=True, host='localhost', port=8050)
