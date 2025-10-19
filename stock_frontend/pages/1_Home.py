# pages/1_Home.py
# Sidebar controls (kept here for convenience, but persistent across pages via query params if desired)
from datetime import date, timedelta
from turtle import pd, st
import yfinance as yf


with st.sidebar:
    st.header("Controls")
    ticker = st.text_input("Stock ticker", value="AAPL")
    today = date.today()
default_start = today - timedelta(days=365)
start_date = st.date_input("Start date", value=default_start)
end_date = st.date_input("End date", value=today)
future_days = st.slider("Prediction days", min_value=1, max_value=365, value=30)
fetch_btn = st.button("Fetch Data")
predict_btn = st.button("Run Prediction")


@st.cache_data(ttl=60*60)
def fetch_stock(ticker, start, end):
    try:
        df = yf.download(ticker, start=start, end=end, progress=False)
        if df.empty:
            return None
        df.index = pd.to_datetime(df.index)
        return df
    except Exception as e:
        st.error(f"Error fetching data: {e}")
    return None


col1, col2 = st.columns([2,1])
with col1:
    st.subheader(f"Overview — {ticker.upper()}")
st.write("Enter a ticker on the left and click **Fetch Data**. You can switch pages afterward to see analytics and predictions.")


with col2:
    st.subheader("Quick stats")
st.metric("Selected ticker", ticker.upper())


if fetch_btn:
    with st.spinner("Fetching data..."):
        df = fetch_stock(ticker, start_date, end_date)


if df is None:
    st.warning("No data returned. Check the ticker symbol or date range.")
else:
    st.success("Data fetched — go to Analytics or Prediction pages!")
    st.subheader("Latest data preview")
    st.dataframe(df.tail(5))
    st.subheader("Summary metrics")
    st.metric("Last Close", f"${df['Close'].iloc[-1]:.2f}")
    st.metric("Period % Change", f"{(df['Close'].iloc[-1]/df['Close'].iloc[0]-1)*100:.2f}%")


# store in session_state so other pages can use it
if 'fetched' not in st.session_state:
    st.session_state['fetched'] = {}


if fetch_btn and df is not None:
    st.session_state['fetched'][ticker.upper()] = df


# Quick help / instructions
st.markdown("---")
st.write("**Tips:** Use the Analytics page to view interactive charts (candlestick, moving averages). Use the Prediction page to run a simple Linear Regression forecast.")