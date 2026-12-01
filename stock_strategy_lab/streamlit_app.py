# Section 1: Import tools for the website, stock data, and calculations.
import pandas as pd
import streamlit as st
import yfinance as yf

# Section 2: Set the browser tab name and show a clean title.
st.set_page_config(page_title="Stock BUY AND HOLD")
st.title("Stock BUY AND HOLD", anchor=False)
st.write("Explore five years of investment performance using Buy and Hold.")

# Section 3: Match each investment name with its Yahoo Finance ticker.
stocks = {
    "0050 - Taiwan 50 ETF": "0050.TW",
    "00631L - Taiwan 50 2x ETF": "00631L.TW",
    "S&P 500 Index": "^GSPC",
    "QQQ - Nasdaq 100 ETF": "QQQ",
    "Philadelphia Semiconductor Index (SOX)": "^SOX",
}
choice = st.selectbox("Choose an investment", list(stocks))

# Section 4: Download five years of weekly prices (ETF-adjusted where available).
# Cache results for one hour so repeated visits are faster.
@st.cache_data(ttl=3600)
def load_prices(ticker):
    data = yf.download(ticker, period="5y", interval="1wk",
                       auto_adjust=True, progress=False, threads=False)
    if data.empty:
        return pd.Series(dtype=float)
    close = data["Close"]
    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]
    return pd.to_numeric(close, errors="coerce").dropna()

# Section 5: Stop gracefully if Yahoo Finance data is unavailable.
try:
    prices = load_prices(stocks[choice])
    if len(prices) < 2 or (prices <= 0).any():
        st.warning("Not enough valid historical data. Please try again later.")
        st.stop()
except Exception:
    st.error("Could not download data. Please try again later.")
    st.stop()

# Section 6: Calculate a hypothetical Buy and Hold investment.
# Initial value is 10,000 units. No additional trades are made.
initial_value = 10000
portfolio = initial_value * prices / prices.iloc[0]
total_return = (portfolio.iloc[-1] / initial_value - 1) * 100
max_drawdown = (portfolio / portfolio.cummax() - 1).min() * 100

# Section 7: Display the dates, three metrics, and portfolio line chart.
st.subheader("Buy and Hold Results")
st.write(f"Period: {prices.index[0].date()} to {prices.index[-1].date()}")
st.write(f"Starting value: {initial_value:,.0f} units")
st.write(f"Final portfolio value: {portfolio.iloc[-1]:,.0f} units")
st.write(f"Total return: {total_return:.2f}%")
st.write(f"Maximum drawdown: {max_drawdown:.2f}%")
st.line_chart(portfolio.rename("Portfolio value"))

# Section 8: Explain data sources and limitations.
st.caption("Data: Yahoo Finance, approximately five years of weekly prices. "
           "ETF prices are adjusted where data are available. "
           "No transaction costs, taxes, or exchange-rate changes are included. "
           "Weekly observations may miss deeper declines between observations.")
if stocks[choice] in ("^GSPC", "^SOX"):
    st.caption("This is an index-price simulation, not a directly investable product. "
               "The index results do not include reinvested dividends.")
if stocks[choice] == "00631L.TW":
    st.caption("00631L targets approximately twice the DAILY return of its index, "
               "not twice its long-term return.")
st.caption("For educational purposes only. Past results do not predict future performance.")
