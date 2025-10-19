# pages/3_Prediction.py
from tracemalloc import start
import streamlit as st
import pandas as pd
import numpy as np
from datetime import date, timedelta
from sklearn.linear_model import LinearRegression
import yfinance as yf
import plotly.graph_objects as go


st.set_page_config(page_title="Prediction - Stock Dashboard", layout="wide")


with st.sidebar:
    st.header("Prediction Controls")
    ticker = st.text_input("Ticker for prediction", value="AAPL")
    today = date.today()
    default_start = today - timedelta(days=365*2)
    start_date = st.date_input("Training start", value=default_start)
    end_date = st.date_input("Training end", value=today)
    future_days = st.slider("Predict days", min_value=1, max_value=365, value=30)
    run = st.button("Run Prediction")


@st.cache_data(ttl=60*60)
def fetch_df(ticker, start, end):
    try:
        df = yf.download(ticker, start=start, end=end, progress=False)
        df.index = pd.to_datetime(df.index)
        return df
    except Exception as e:
        st.error(e)
        return None


if run:
    with st.spinner("Fetching and training model..."):
        df = fetch_df(ticker, start_date, end_date)


if df is None or df.empty:
    st.warning("No historical data — check ticker or dates.")
else:
    st.subheader(f"Prediction (Linear Regression) — {ticker.upper()}")


# Prepare data: use ordinal dates as X, Close as y
df = df.dropna(subset=['Close'])
df = df.reset_index()
df['ordinal'] = df['Date'].map(pd.Timestamp.toordinal)
X = df[['ordinal']].values
y = df['Close'].values


# Fit simple linear regression
model = LinearRegression()
model.fit(X, y)


# Prepare future dates
last_date = df['Date'].iloc[-1]
future_idx = pd.date_range(last_date + pd.Timedelta(days=1), periods=future_days, freq='B')
future_ords = np.array([d.toordinal() for d in future_idx]).reshape(-1,1)
preds = model.predict(future_ords)


# Plot
fig = go.Figure()
fig.add_trace(go.Scatter(x=df['Date'], y=df['Close'], mode='lines', name='Historical Close'))
fig.add_trace(go.Scatter(x=future_idx, y=preds, mode='lines+markers', name='Predicted Close'))
fig.update_layout(height=600, margin=dict(t=40), xaxis_title='Date', yaxis_title='Price')
st.plotly_chart(fig, use_container_width=True)

