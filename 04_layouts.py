import streamlit as st
import time

# sidebar

# Method 1: Object notation (Cleaner)
with st.sidebar:
    st.header("Settings")
    user_mode = st.selectbox("Mode", ["Basic", "Advanced"])

# Method 2: Direct call (Fast but messy)
st.sidebar.button("Click me")


# columns

# Create 3 columns:
# col1 is narrow, col2 is wide (3x), col3 is narrow
col1, col2, col3 = st.columns([1, 3, 1])

with col1:
    st.text("my name is aman singh")

with col2:
    st.subheader("Main Analysis")
    st.line_chart([1, 5, 2, 6])

with col3:
    st.text("This is my column 3")


# tabs

# tab_data, tab_plot, tab_model = st.tabs(["🗃 Data", "📈 Plots", "🤖 Model"])

# with tab_data:
#     st.dataframe(df)

# with tab_plot:
#     st.write("Here is the chart")
#     st.bar_chart(df)

# with tab_model:
#     st.button("Train Model")

# containers

header = st.container()
body = st.container()

with body:
    st.write("I am the body, but I am written first in code!")

with header:
    st.title("I am the Header")  # This will appear ABOVE the body


# empty

status_text = st.empty()  # Reserve a spot
status_text.write("Starting...")

time.sleep(1)
status_text.write("Running...")  # Replaces "Starting..."

time.sleep(1)
status_text.write("Done!")  # Replaces "Running..."


# form

with st.form("my_form"):
    col1, col2 = st.columns(2)
    with col1:
        st.text_input("First Name")
    with col2:
        st.text_input("Last Name")

    # Script pauses here until clicked on submit
    if st.form_submit_button("Submit"):
        st.write("Processing...")
