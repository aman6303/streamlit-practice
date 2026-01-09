import streamlit as st

# caching data

import streamlit as st
import pandas as pd
import time


@st.cache_data
def load_csv(filename):
    # Simulate a slow process
    time.sleep(3)
    df = pd.read_csv(filename)
    return df


st.write("App started...")

# First run: Takes 3 seconds
# Second run (after you click a button): Instant
df = load_csv("large_dataset.csv")

st.dataframe(df)
