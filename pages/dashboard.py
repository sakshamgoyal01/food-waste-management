import streamlit as st
from utils.crud import run_query

st.title("📊 Analytics Dashboard")

st.header("Food Providers & Receivers")
st.write(run_query("SELECT city, COUNT(*) AS total_providers FROM providers GROUP BY city"))
st.write(run_query("SELECT type, COUNT(*) FROM providers GROUP BY type"))
st.write(run_query("SELECT receiver_id, COUNT(*) AS total_claims FROM claims GROUP BY receiver_id ORDER BY total_claims DESC"))

st.header("Food Listings & Availability")
st.write(run_query("SELECT SUM(quantity) AS total_food_quantity FROM food_listings"))
st.write(run_query("SELECT location, COUNT(*) FROM food_listings GROUP BY location"))
st.write(run_query("SELECT food_type, COUNT(*) FROM food_listings GROUP BY food_type"))

st.header("Claims & Distribution")
st.write(run_query("SELECT food_id, COUNT(*) FROM claims GROUP BY food_id"))
st.write(run_query("""
    SELECT provider_id, COUNT(*) FROM claims
    JOIN food_listings USING(food_id)
    GROUP BY provider_id ORDER BY COUNT(*) DESC
"""))
st.write(run_query("""
    SELECT status, COUNT(*)*100.0 / (SELECT COUNT(*) FROM claims) AS percentage
    FROM claims GROUP BY status
"""))

st.header("Insight Metrics")
st.write(run_query("SELECT receiver_id, AVG(food_id) as avg_food_claimed FROM claims GROUP BY receiver_id"))
st.write(run_query("""
    SELECT meal_type, COUNT(*) FROM food_listings
    JOIN claims USING(food_id)
    GROUP BY meal_type ORDER BY COUNT(*) DESC
"""))
st.write(run_query("""
    SELECT provider_id, SUM(quantity) AS total_donated
    FROM food_listings GROUP BY provider_id
"""))
