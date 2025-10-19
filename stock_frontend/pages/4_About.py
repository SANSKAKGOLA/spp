# pages/4_About.py
import streamlit as st

# Page configuration
st.set_page_config(page_title="About - Stock Dashboard", layout="wide")

# Custom CSS (optional)
def local_css(file_name):
    try:
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass

local_css("assets/style.css")

# ------------------ Page Content ------------------
st.title("📊 About This App")
st.write(
    """
    This interactive **Stock Market Dashboard** is built entirely in **Python** using 
    **Streamlit**, **yfinance**, **Plotly**, and **scikit-learn**.  
    It provides live financial data, beautiful analytics, and basic AI-powered predictions — 
    all without writing a single line of HTML, CSS, or JavaScript.
    """
)

st.markdown("---")
st.subheader("🚀 Features")
st.write(
    """
    - **Real-time stock data** using Yahoo Finance (`yfinance`)
    - **Interactive visualizations** powered by Plotly  
    - **Basic AI predictions** with Linear Regression  
    - **Multi-page navigation** using Streamlit’s built-in pages  
    - **Custom branding and styling** using CSS  
    - **Fully responsive, dark-mode compatible layout**
    """
)

st.markdown("---")
st.subheader("🧠 Technologies Used")
col1, col2, col3 = st.columns(3)
col1.markdown("- Streamlit\n- Plotly")
col2.markdown("- yfinance\n- pandas / numpy")
col3.markdown("- scikit-learn\n- datetime")

st.markdown("---")
st.subheader("👨‍💻 Developer Notes")
st.write(
    """
    - This project is open-source and designed for educational and professional use.
    - The structure is modular, so you can easily extend it with more pages or APIs.
    - For advanced forecasting, consider integrating **Prophet** or **LSTM** models.
    """
)

st.markdown("---")
st.subheader("⚙️ How to Run This App Locally")
st.code(
    """
    # 1️⃣ Install dependencies
    pip install -r requirements.txt

    # 2️⃣ Run the Streamlit app
    streamlit run app.py
    """,
    language="bash",
)

st.markdown(
    """
    **To deploy on Streamlit Cloud:**
    1. Push this project to a GitHub repository  
    2. Go to [Streamlit Cloud](https://streamlit.io/cloud)  
    3. Create a new app → select your repo → set main file = `app.py`  
    4. Deploy 🎉
    """
)

st.markdown("---")
st.subheader("💡 Credits")
st.write(
    """
    **Developed by:** Sanskar Gola  
    **Framework:** Streamlit  
    **Version:** 1.0  
    **License:** MIT  
    """
)
