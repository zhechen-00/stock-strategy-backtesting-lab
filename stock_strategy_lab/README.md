# Stock BUY AND HOLD Backtesting Lab

A beginner-friendly, deployed Python web application showing a hypothetical five-year Buy and Hold investment.

Public website: https://stock-strategy-backtesting-lab-m6l6dmbgcid7zizehezhz8.streamlit.app

## Purpose

Explore the relationship between investment return and downside risk. Particularly, users can inspect 0050 (Taiwan 50 ETF) and 00631L (daily 2x leveraged ETF) individually using the same three indicators.

## Assets

0050, 00631L, S&P 500 Index, QQQ ETF, and Philadelphia Semiconductor Index (SOX).

## Features

Select one asset to see its actual available historical dates, hypothetical initial investment value of 10,000 units, final portfolio value, total return, maximum drawdown, and a line chart.

## Method

yfinance retrieves approximately five years of weekly prices from Yahoo Finance. pandas is used for calculations. The initial investment is held without trading, additional deposits, or withdrawals. ETF prices are adjusted where available. Index price simulations do not represent directly investable products and exclude dividend reinvestment. Transaction fees, taxes, and FX are excluded. No predictive model is used.

## Run locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

The eight numbered sections in streamlit_app.py explain the purpose of each part.
