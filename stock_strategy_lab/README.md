# Stock BUY AND HOLD

This is my Python final bonus project. I am interested in stocks, so I made a simple website to see what would happen if I bought an investment about five years ago and kept holding it.

Website: https://stock-strategy-backtesting-lab-m6l6dmbgcid7zizehezhz8.streamlit.app/

There are five choices: 0050, 00631L, S&P 500, QQQ, and SOX. I can also change the starting amount.

The website shows the final value, total return, maximum drawdown, percentage of rising weeks, and a line chart. I used yfinance to get prices, pandas for calculations, and Streamlit for the website.

I also tried to use what I practiced during the midterm: functions, dictionaries, loops, if statements, and error handling.

This is a simple learning project. It doesn't include fees, taxes, or exchange-rate changes. S&P 500 and SOX are index simulations, and 00631L targets about twice the daily index return, not twice the long-term return.
