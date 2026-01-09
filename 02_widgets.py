import streamlit as st
import pandas as pd

# boolean widgets

st.button("this is my button")

st.toggle("toggle")
st.checkbox("select this box")

# selection widgets

st.radio("select any option: ", ["option1", "option2"])
st.selectbox("select any option: ", [1, 2, 3, 4, 5, 6])
st.multiselect(
    "select appropriate options: ",
    [
        2,
        3,
        45,
        5,
    ],
)  # return list

# number widgets

st.number_input("Enter your input number", min_value=10, max_value=100)
st.slider("Enter your input number", min_value=10, max_value=100)


# text widgets

api_key = st.text_input("OpenAI API Key", type="password")
prompt = st.text_area("Enter your prompt", height=150)

# file uploader

file = st.file_uploader("Upload CSV", type=["csv", "excel"])
if file:
    df = pd.read_csv(file)

# data editor

df = pd.DataFrame({"Task": ["Buy Milk", "Walk Dog"], "Done": [False, False]})

# The user can click the checkboxes inside the table!
edited_df = st.data_editor(df)

# You can now use 'edited_df' which contains the user's changes
if edited_df["Done"].all():
    st.balloons()

# getting dob

mydob = st.date_input("Select your date of birth: ")
st.write(f"Your dob is {mydob}")
