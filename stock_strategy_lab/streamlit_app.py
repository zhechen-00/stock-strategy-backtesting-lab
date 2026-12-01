# Section 1: Import tools for data and the website.
import pandas as pd
import streamlit as st
import yfinance as yf

# Section 2: Set the page title.
st.set_page_config(page_title="BUY AND HOLD")
st.title("BUY AND HOLD", anchor=False)
st.write("用近五年的歷史資料，觀察買進並持有的投資績效。")

# Section 3: Let the user choose an asset and starting amount.
stocks = {
    "0050－元大台灣50 ETF": "0050.TW",
    "00631L－元大台灣50正2 ETF": "00631L.TW",
    "標普500指數": "^GSPC",
    "QQQ－納斯達克100 ETF": "QQQ",
    "費城半導體指數（SOX）": "^SOX",
}
choice = st.selectbox("選擇投資標的", list(stocks))
initial_value = st.number_input(
    "初始資產（新台幣元）", min_value=1000, value=10000, step=1000
)

# Section 4: Download weekly closing prices and remove missing values.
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

# Section 5: Check data before calculating.
try:
    prices = load_prices(stocks[choice])
    if len(prices) < 2 or (prices <= 0).any():
        st.warning("有效的歷史資料不足，請稍後再試。")
        st.stop()
except Exception:
    st.error("無法下載歷史資料，請稍後再試。")
    st.stop()

# Section 6: Calculate returns, drawdown, and the percentage of rising weeks.
def calculate_performance(prices, money):
    portfolio = money * prices / prices.iloc[0]
    total_return = (portfolio.iloc[-1] / money - 1) * 100
    max_drawdown = (portfolio / portfolio.cummax() - 1).min() * 100

    weekly_returns = prices.pct_change().dropna()
    up_weeks = 0
    for weekly_return in weekly_returns:
        if weekly_return > 0:
            up_weeks += 1
    up_rate = up_weeks / len(weekly_returns) * 100
    return portfolio, total_return, max_drawdown, up_rate

portfolio, total_return, max_drawdown, up_rate = calculate_performance(
    prices, initial_value
)

# Section 7: Show results and an interactive chart.
st.subheader("績效", anchor=False)
st.write(f"資料期間：{prices.index[0].date()} 至 {prices.index[-1].date()}")
st.write(f"初始資產：新台幣 {initial_value:,.0f} 元")
st.write(f"模擬最終資產：新台幣 {portfolio.iloc[-1]:,.0f} 元")
st.write(f"累積報酬率：{total_return:.2f}%")
st.write(f"最大回撤：{max_drawdown:.2f}%")
st.write(f"上漲週比例：{up_rate:.2f}%")
st.line_chart(portfolio.rename("資產價值（新台幣元）"))

# Section 8: Describe the data and limitations.
st.caption("資料來源：Yahoo Finance，約五年的每週歷史價格。"
           "ETF 使用資料來源提供的調整後價格；未計交易成本、稅金及匯率變動。"
           "最大回撤僅根據每週價格計算；上漲週比例不是交易勝率。")
if stocks[choice] in ("^GSPC", "^SOX"):
    st.caption("此結果為指數價格模擬，指數本身無法直接買進，且未包含股息再投資。")
if stocks[choice] == "00631L.TW":
    st.caption("00631L 的目標是追蹤標的指數每日約兩倍報酬，不代表長期報酬固定為兩倍。")
if stocks[choice] in ("^GSPC", "QQQ", "^SOX"):
    st.caption("美股模擬報酬未計匯率變動，非實際新台幣報酬。")
st.caption("作者：醫學一 董哲誠 B15401071")
