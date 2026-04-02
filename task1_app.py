import streamlit as st
import pandas as pd

st.title("Task 1 - Sales App")
st.subheader("Basic filter in main page")

data = {
    "Product": ["Laptop", "Shirt", "Phone", "Pants", "Tablet"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics"],
    "Sales": [1500, 500, 1200, 700, 900]
}

df = pd.DataFrame(data)

category = st.selectbox("Select Category", df["Category"].unique())

filtered_df = df[df["Category"] == category]

st.dataframe(filtered_df)