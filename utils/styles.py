import streamlit as st

def load_custom_css():
    st.markdown("""
        <style>
        .reportview-container .main {
            background-color: #f8f9fa;
        }
        .sidebar .sidebar-content {
            background-color: #dff0d8;
        }
        .stButton > button {
            color: white;
            background-color: #28a745;
        }
        </style>
    """, unsafe_allow_html=True)
