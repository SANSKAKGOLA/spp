# app.py
import streamlit as st
from PIL import Image
import base64


# Page config
st.set_page_config(page_title="Stock Dashboard (Python)", layout="wide", initial_sidebar_state="expanded")


# Load CSS
def local_css(file_name):
    try:
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("assets/style.css not found — continue without custom styles.")


local_css("assets/style.css")


# Header / Branding
with st.container():
    col1, col2 = st.columns([0.1, 0.9])
with col1:
# Minimal inline logo (SVG or fallback). If you want a file, replace this with Image.open
    st.markdown("<img class='logo' src='https://static.streamlit.io/examples/dice.jpg' height='48'>", unsafe_allow_html=True)
with col2:
    st.markdown("<h1 style='margin:0'>Python-only Stock Dashboard</h1><p style='margin:0'>Built with Streamlit, yfinance, plotly & scikit-learn</p>", unsafe_allow_html=True)


st.markdown("---")


st.write("Use the **sidebar** to select a ticker, date range, and interact with the app. Navigate pages using the left menu (Streamlit's pages).")


st.info("This project contains multiple pages: Home, Analytics, Prediction, and About. Use the left sidebar (pages) to switch.")


# Small footer for quick run instructions
st.markdown("---")
st.caption("Run locally: `pip install -r requirements.txt` → `streamlit run app.py`")