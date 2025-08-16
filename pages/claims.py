import streamlit as st
from utils.crud import run_query, run_action

st.title("📦 Claims Management")

tab1, tab2, tab3, tab4 = st.tabs(["📄 View", "➕ Add", "✏️ Update", "🗑️ Delete"])

with tab1:
    df = run_query("""
        SELECT c.claim_id, c.food_id, f.food_name, c.receiver_id, r.name as receiver_name,
               c.status, c.timestamp
        FROM claims c
        JOIN food_listings f ON c.food_id = f.food_id
        JOIN receivers r ON c.receiver_id = r.receiver_id
        ORDER BY claim_id
    """)
    st.dataframe(df, use_container_width=True)

with tab2:
    with st.form("add_claim"):
        food_id = st.number_input("Food ID", min_value=1)
        receiver_id = st.number_input("Receiver ID", min_value=1)
        status = st.selectbox("Status", ["Pending", "Completed", "Cancelled"])
        submit = st.form_submit_button("Add")
        if submit:
            run_action("""
                INSERT INTO claims (food_id, receiver_id, status, timestamp)
                VALUES (%s, %s, %s, NOW())
            """, (food_id, receiver_id, status))
            st.success("Claim Added!")

with tab3:
    cid = st.number_input("Claim ID to Update", min_value=1)
    column = st.selectbox("Column to Update", ["food_id","receiver_id","status"])
    new_val = st.text_input("New Value")
    if st.button("Update"):
        run_action(f"UPDATE claims SET {column}=%s WHERE claim_id=%s", (new_val, cid))
        st.success("Updated Successfully!")

with tab4:
    cidd = st.number_input("Claim ID to Delete", min_value=1)
    if st.button("Delete"):
        run_action("DELETE FROM claims WHERE claim_id=%s", (cidd,))
        st.success("Deleted Successfully!")
