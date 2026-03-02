import streamlit as st
import pandas as pd

st.title("My First Streamlit App")
st.write("This is a live web application written entirely in Python!")

# Create a sample DataFrame
data = pd.DataFrame({
    'Product': ['Laptop', 'Phone', 'Tablet'],
    'Price': [50000, 30000, 20000]
})

st.dataframe(data)
st.metric(label="Total Revenue", value="₹1,00,000", delta="+15%")

import streamlit as st
import plotly.express as px

# Create a Plotly chart
fig = px.bar(data, x='Product', y='Price', title='Product Prices')

# Display it in Streamlit
st.plotly_chart(fig)