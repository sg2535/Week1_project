import streamlit as st

from components.ai_chat_tab import render_ai_chat_tab
from components.data_upload_tab import render_data_upload_tab
from components.historical_performance_tab import render_historical_performance_tab
from components.portfolio_view_tab import render_portfolio_view_tab


st.set_page_config(page_title="US Stock Portfolio Analyst", page_icon="📈", layout="wide")


if "cleaned_df" not in st.session_state:
    st.session_state.cleaned_df = None
if "portfolio_snapshot" not in st.session_state:
    st.session_state.portfolio_snapshot = {}
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "latest_portfolio_summary" not in st.session_state:
    st.session_state.latest_portfolio_summary = "Upload a CSV to generate a portfolio summary."


st.title("US Stock Portfolio Analyst Agent")
st.caption("Upload your transaction history and get a FIFO-based portfolio view, performance metrics, and AI-assisted analysis.")


tab1, tab2, tab3, tab4 = st.tabs(
    [
        "Data Upload",
        "Consolidated Portfolio View",
        "Historical Performance",
        "AI Analyst Chat",
    ]
)

with tab1:
    render_data_upload_tab()

with tab2:
    render_portfolio_view_tab()

with tab3:
    render_historical_performance_tab()

with tab4:
    render_ai_chat_tab()
