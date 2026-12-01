# Section 1: Import tools for the website, stock data, and calculations.
import pandas as pd
import streamlit as st
import yfinance as yf

# Section 2: Set the browser tab name and show the website introduction.
st.set_page_config(page_title="BUY AND HOLD")
st.title("BUY AND HOLD", anchor=False)
st.write("使用近五年的歷史資料，觀察買進並持有的投資表現。")

# Section 3: Match the Chinese asset names with Yahoo Finance tickers.
stocks = {
    "0050－元大台灣50 ETF": "0050.TW",
    "00631L－元大台灣50正2 ETF": "00631L.TW",
    "標普500指數": "^GSPC",
    "QQQ－納斯達克100 ETF": "QQQ",
    "費城半導體指數（SOX）": "^SOX",
}
choice = st.selectbox("選擇投資標的", list(stocks))

# Section 4: Download five years of weekly prices (ETF-adjusted where available).
# Cache results for one hour to avoid repeated downloads.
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

# Section 5: Show a friendly message if historical data cannot be loaded.
try:
    prices = load_prices(stocks[choice])
    if len(prices) < 2 or (prices <= 0).any():
        st.warning("有效的歷史資料不足，請稍後再試。")
        st.stop()
except Exception:
    st.error("無法下載歷史資料，請稍後再試。")
    st.stop()

# Section 6: Calculate the hypothetical Buy and Hold portfolio.
# Start with 10,000 units and make no additional trades.
initial_value = 10000
portfolio = initial_value * prices / prices.iloc[0]
total_return = (portfolio.iloc[-1] / initial_value - 1) * 100
max_drawdown = (portfolio / portfolio.cummax() - 1).min() * 100

# Section 7: Display portfolio results and an interactive line chart.
st.subheader("買進並持有回測結果", anchor=False)
st.write(f"資料期間：{prices.index[0].date()} 至 {prices.index[-1].date()}")
st.write(f"初始資產：新台幣 {initial_value:,.0f} 元")
st.write(f"模擬最終資產：新台幣 {portfolio.iloc[-1]:,.0f} 元")
st.write(f"累積報酬率：{total_return:.2f}%")
st.write(f"最大回撤：{max_drawdown:.2f}%")
st.line_chart(portfolio.rename("資產價值（新台幣元）"))

# Section 8: Explain data sources and the limits of this simulation.
st.caption("資料來源：Yahoo Finance，約五年的每週歷史價格。"
           "ETF 使用資料來源提供的調整後價格；未計交易成本、稅金及匯率變動。"
           "每週資料可能忽略週內更大的跌幅。")
if stocks[choice] in ("^GSPC", "^SOX"):
    st.caption("此結果為指數價格模擬，指數本身無法直接買進，且未包含股息再投資。")
if stocks[choice] == "00631L.TW":
    st.caption("00631L 的目標是追蹤標的指數每日約兩倍報酬，不代表長期報酬固定為兩倍。")
st.caption("美股及美股指數以固定匯率假設換算為新台幣等值，未反映實際匯率變動。")
st.caption("僅供課堂學習，不構成投資建議；歷史績效不代表未來表現。")
