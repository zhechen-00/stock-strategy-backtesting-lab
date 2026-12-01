# Stock BUY AND HOLD

This is my Python final bonus project. I am interested in stock investing, so I made a simple website to see what would happen if I bought an investment about five years ago and kept holding it.

Website: https://stock-strategy-backtesting-lab-m6l6dmbgcid7zizehezhz8.streamlit.app/

I included five choices: 0050, 00631L, S&P 500, QQQ, and SOX.

The website uses Yahoo Finance data and starts with a hypothetical 10,000 units. After choosing an investment, it shows the final value, total return, maximum drawdown, and a line chart.

I used Python, yfinance, pandas, and Streamlit. The code is in `streamlit_app.py`, with short comments explaining each part.

To run it on a computer:

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

This is a simple learning project. It does not include fees, taxes, or currency changes. S&P 500 and SOX are index-price simulations, not investments that can be bought directly. Also, 00631L aims for twice the *daily* index return, not twice the long-term return.
