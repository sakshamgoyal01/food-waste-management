import streamlit as st
from utils.styles import load_custom_css
from db.init_db import init_db

# Page config
st.set_page_config(
    page_title="Local Food Wastage Management System",
    page_icon="🍱",
    layout="wide"
)

# Custom styles
load_custom_css()

# Sidebar
st.sidebar.title("🍱 Local Food Wastage Manager")
st.sidebar.subheader("📌 Navigation")
st.sidebar.info("Use the menu on the left to manage providers, receivers, food listings, claims, and view analytics under 'Pages'.\n\nUse the controls below for system setup:")

# Initialize DB
if st.sidebar.button("⚠️ Initialize / Reset DB (Load CSVs)"):
    with st.spinner("Setting up database and loading data..."):
        init_db()
    st.success("✅ Database initialized & CSV data loaded successfully!")

st.sidebar.markdown("---")
st.sidebar.markdown("🔄 *Make sure your PostgreSQL is running before pressing the above button.*")

# Main landing content
st.markdown("""
    <h1 style='text-align:center;margin-bottom:0;'>🍽️ Local Food Wastage Management System</h1>
    <h4 style='text-align:center;margin-top:5px;color:gray;'>Connecting surplus food providers with receivers in need</h4>
""", unsafe_allow_html=True)

st.write("")
col1, col2 = st.columns([2, 1], gap='large')


st.success("""
The Food Wastage Management System facilitates **food rescue and redistribution** by allowing:
- 🏪 **Providers (restaurants, stores, households)** to list surplus food
- 🤝 **Receivers (NGOs, community centers, individuals)** to claim available food
- 🔁 Promotes **circular economy** and supports **social good**
- 📊 Comes with a full **analytics dashboard**, CRUD controls, and operational workflows
""")

