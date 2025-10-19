import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Streamlit Demo", layout="centered")

st.title("📊 Streamlit Sample App")
st.write("Welcome to your first Streamlit dashboard!")

# Slider input
num = st.slider("Select a number", 1, 100)
st.write(f"You selected: {num}")

# Random data chart
chart_data = pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])
st.line_chart(chart_data)

# Text input
name = st.text_input("What's your name?")
if name:
    st.success(f"Hello, {name} 👋")