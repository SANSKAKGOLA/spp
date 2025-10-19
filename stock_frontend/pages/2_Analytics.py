# pages/2_Analytics.py
from tracemalloc import start
import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import date, timedelta


st.set_page_config(page_title="Analytics - Stock Dashboard", layout="wide")


# Sidebar (mirror controls for convenience)
with st.sidebar:
    st.header("Analytics Controls")
    ticker = st.text_input("Ticker for analytics", value="AAPL")
    today = date.today()
    default_start = today - timedelta(days=365)
    start_date = st.date_input("Start", value=default_start)
    end_date = st.date_input("End", value=today)
    fetch = st.button("Fetch for Analytics")


@st.cache_data(ttl=60*60)
def load(ticker, start, end):
    try:
        df = yf.download(ticker, start=start, end=end, progress=False)
        df.index = pd.to_datetime(df.index)
        return df
    except Exception as e:
        st.error(e)
        return None


if fetch:
    with st.spinner("Loading historical data..."):
        df = load(ticker, start_date, end_date)


if df is None or df.empty:
    st.warning("No data loaded — check ticker and dates.")
else:
# Compute moving averages
    df['MA50'] = df['Close'].rolling(window=50).mean()
    df['MA200'] = df['Close'].rolling(window=200).mean()


st.title(f"Analytics — {ticker.upper()}")


# layout: left chart, right stats
c1, c2 = st.columns([3,1])
with c1:
    st.subheader("Historical Price (Candlestick)")
    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=df.index, open=df['Open'], high=df['High'], low=df['Low'], close=df['Close'], name='Price'))
    fig.add_trace(go.Scatter(x=df.index, y=df['MA50'], mode='lines', name='MA50'))
    fig.add_trace(go.Scatter(x=df.index, y=df['MA200'], mode='lines', name='MA200'))
    fig.update_layout(xaxis_rangeslider_visible=False, height=600, margin=dict(t=40))
    st.plotly_chart(fig, use_container_width=True)


with c2:
    st.subheader("Statistics")
    st.metric("Average Close", f"${df['Close'].mean():.2f}")
    st.metric("Max Close", f"${df['Close'].max():.2f}")
    st.metric("Min Close", f"${df['Close'].min():.2f}")
    st.metric("Std Dev", f"${df['Close'].std():.2f}")
    pct_change = (df['Close'].iloc[-1]/df['Close'].iloc[0]-1)*100
    st.metric("% Change", f"{pct_change:.2f}%")


st.subheader("Data table")
st.dataframe(df.tail(10))

if not fetch:
    st.info("Enter ticker + date range in the sidebar and click 'Fetch for Analytics' to load interactive charts.")
