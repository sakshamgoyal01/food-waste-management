import streamlit as st
import plotly.express as px
from utils.crud import run_query

st.title("📈 Insights & Visualization")

# ─────────────────────────────────────────── KPI CARDS ─────────────────────────────────────────── #

kpi1 = run_query("SELECT COUNT(*) total FROM providers").iloc[0]['total']
kpi2 = run_query("SELECT COUNT(*) total FROM receivers").iloc[0]['total']
kpi3 = run_query("SELECT COUNT(*) total FROM food_listings").iloc[0]['total']
kpi4 = run_query("SELECT COUNT(*) total FROM claims").iloc[0]['total']

kpi5_df = run_query("""
    SELECT COUNT(*) FILTER(WHERE status='Completed') * 100.0 / COUNT(*) as pct
    FROM claims
""")
kpi5 = round(kpi5_df.iloc[0]['pct'], 2)

kpi6 = run_query("""
    SELECT location, COUNT(*) AS c FROM food_listings
    GROUP BY location ORDER BY c DESC LIMIT 1
""").iloc[0]['location']

kpi7 = run_query("""
    SELECT meal_type, COUNT(*) as c 
    FROM food_listings JOIN claims USING(food_id)
    GROUP BY meal_type ORDER BY c DESC LIMIT 1
""").iloc[0]['meal_type']

col1, col2, col3, col4 = st.columns(4)
col1.metric("🏪 Providers", kpi1)
col2.metric("🤝 Receivers", kpi2)
col3.metric("🍽️ Food Listings", kpi3)
col4.metric("📦 Claims", kpi4)

col5, col6, col7 = st.columns(3)
col5.metric("✅ % Claims Completed", f"{kpi5}%")
col6.metric("📍 Top Listing City", kpi6)
col7.metric("🍱 Most Demanded Meal", kpi7)

st.write("")

# ───────────────────────────────────────── LAYOUT WITH TABS ───────────────────────────────────── #

tab = st.tabs(["📊 Visualizations", "⚙️ Filters"])[0]

with tab:
    # Two-per-row grid
    c1, c2 = st.columns(2)

    # Chart 1 – Food Listings by City
    d1 = run_query("SELECT location AS city, COUNT(*) total_listings FROM food_listings GROUP BY location")
    fig1 = px.bar(d1, x="city", y="total_listings", title="Food Listings by City", animation_frame="city")
    c1.plotly_chart(fig1, use_container_width=True)

    # Chart 2 – Food Type Distribution
    d2 = run_query("SELECT food_type, COUNT(*) as count FROM food_listings GROUP BY food_type")
    fig2 = px.pie(d2, names="food_type", values="count", title="Food Type Distribution")
    c2.plotly_chart(fig2, use_container_width=True)

    st.markdown("---")

    c3, c4 = st.columns(2)

    # Chart 3 – Claims Status
    d3 = run_query("SELECT status, COUNT(*) as count FROM claims GROUP BY status")
    fig3 = px.pie(d3, names="status", values="count", title="Claims Status")
    c3.plotly_chart(fig3, use_container_width=True)

    # Chart 4 – Top Providers by Quantity
    d4 = run_query("""
        SELECT p.name, SUM(f.quantity) AS total
        FROM providers p JOIN food_listings f ON p.provider_id = f.provider_id
        GROUP BY p.name ORDER BY total DESC LIMIT 10
    """)
    fig4 = px.bar(d4, x="name", y="total", title="Top Providers by Quantity", animation_frame="name")
    c4.plotly_chart(fig4, use_container_width=True)

    st.markdown("---")
    c5, c6 = st.columns(2)

    # Chart 5 – Meal Type Demand
    d5 = run_query("""
        SELECT meal_type, COUNT(*) as cnt
        FROM food_listings JOIN claims USING(food_id)
        GROUP BY meal_type
    """)
    fig5 = px.bar(d5, x="meal_type", y="cnt", title="Meal Type Demand", animation_frame="meal_type")
    c5.plotly_chart(fig5, use_container_width=True)

    # Chart 6 – Claims Over Time
    d6 = run_query("""
        SELECT DATE(timestamp) AS date, COUNT(*) AS n_claims FROM claims GROUP BY date ORDER BY date
    """)
    fig6 = px.line(d6, x="date", y="n_claims", title="Claims Over Time")
    c6.plotly_chart(fig6, use_container_width=True)

st.success("Visualizations generated with Plotly ✨ (Tip: hover and click on legends to filter, use Plotly toolbar for download)")
