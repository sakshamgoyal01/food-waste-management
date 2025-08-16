import streamlit as st
from utils.crud import run_query, run_action

st.title("🍽️ Food Listings Management")

tab1, tab2, tab3, tab4 = st.tabs(["📄 View", "➕ Add", "✏️ Update", "🗑️ Delete"])

with tab1:
    df = run_query("SELECT * FROM food_listings ORDER BY food_id")
    st.dataframe(df, use_container_width=True)

with tab2:
    with st.form("add_food"):
        food_name = st.text_input("Food Name")
        quantity = st.number_input("Quantity", min_value=1)
        expiry_date = st.date_input("Expiry Date")
        provider_id = st.number_input("Provider ID", min_value=1)
        provider_type = st.text_input("Provider Type")
        location = st.text_input("Location")
        food_type = st.selectbox("Food Type", ["Vegetarian", "Non-Vegetarian", "Vegan"])
        meal_type = st.selectbox("Meal Type", ["Breakfast", "Lunch", "Dinner", "Snacks"])
        add_btn = st.form_submit_button("Add")

        if add_btn:
            run_action("""
                INSERT INTO food_listings
                (food_name, quantity, expiry_date, provider_id, provider_type,
                 location, food_type, meal_type)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (food_name, quantity, expiry_date, provider_id, provider_type,
                  location, food_type, meal_type))
            st.success("Food item added!")

with tab3:
    update_id = st.number_input("Food ID to Update", min_value=1)
    column = st.selectbox("Column to Update", [
        "food_name","quantity","expiry_date","provider_id","provider_type","location","food_type","meal_type"
    ])
    new_val = st.text_input("New Value")
    if st.button("Update"):
        run_action(f"UPDATE food_listings SET {column} = %s WHERE food_id = %s", (new_val, update_id))
        st.success("Updated Successfully!")

with tab4:
    del_id = st.number_input("Food ID to Delete", min_value=1)
    if st.button("Delete"):
        run_action("DELETE FROM food_listings WHERE food_id = %s", (del_id,))
        st.success("Deleted Successfully!")
