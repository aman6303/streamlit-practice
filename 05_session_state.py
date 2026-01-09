import streamlit as st

# 1. Initialization (Check if key exists, if not, create it)
if "count" not in st.session_state:
    st.session_state.count = 0

# 2. Modification
if st.button("Increment"):
    st.session_state.count += 1

# 3. Read
st.write(f"Count: {st.session_state.count}")


# help in automatic synchronization

st.title("Metric Converter")

# Initialize state
if "celsius" not in st.session_state:
    st.session_state.celsius = 0.0

if "fahrenheit" not in st.session_state:
    st.session_state.fahrenheit = 32.0


# Callback functions to sync the two inputs
def update_f():
    # Calculate F based on C
    c = st.session_state.celsius
    st.session_state.fahrenheit = (c * 9 / 5) + 32


def update_c():
    # Calculate C based on F
    f = st.session_state.fahrenheit
    st.session_state.celsius = (f - 32) * 5 / 9


col1, col2 = st.columns(2)

with col1:
    # We bind this input to 'celsius' key
    # on_change=update_f runs BEFORE the script reruns
    st.number_input("Celsius", key="celsius", on_change=update_f)

with col2:
    # We bind this input to 'fahrenheit' key
    st.number_input("Fahrenheit", key="fahrenheit", on_change=update_c)
