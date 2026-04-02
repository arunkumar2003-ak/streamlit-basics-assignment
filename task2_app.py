import streamlit as st
import pandas as pd

st.title("Task 2 - Sales Dashboard")
st.subheader("Sidebar filter + chart")

data = {
    "Product": ["Laptop", "Shirt", "Phone", "Pants", "Tablet"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics"],
    "Sales": [1500, 500, 1200, 700, 900]
}

df = pd.DataFrame(data)

category = st.sidebar.selectbox("Select Category", df["Category"].unique())

filtered_df = df[df["Category"] == category]

st.dataframe(filtered_df)

st.line_chart(filtered_df["Sales"])