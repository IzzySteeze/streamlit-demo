import streamlit as st
import pandas as pd
import numpy as np

# Title
st.title("My First Streamlit App 🎈")

# Text input
name = st.text_input("What's your name?")

if st.button("Greet Me"):
    if name:
        st.success(f"Hello, {name}! 👋 Welcome to the app.")
    else:
        st.warning("Please enter your name.")

# Slider input
number = st.slider("Pick a number", 1, 100)
st.write(f"You picked: {number}")

# Simple line chart
data = pd.DataFrame({
    'x': np.arange(1, 101),
    'y': np.random.randn(100).cumsum()
})
st.line_chart(data.set_index('x'))
