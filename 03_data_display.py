import streamlit as st
import pandas as pd
import numpy as np

# we can use write to render anything on the display
st.write("Hello World")  # Renders text
st.write(pd.DataFrame({"a": [1, 2], "b": [3, 4]}))  # Renders a dataframe
st.write(1234)  # Renders a number

df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
df  # This automatically renders the dataframe!


# we can print text on display

st.title("This is my app")
st.subheader("This is my sub header")

st.text("This is my text")
st.write("This is write")

mychoice = st.selectbox(
    "which game do you like? ", ["Hockey", "chess", "Football", "Cricket"]
)

st.write(f"You have selected {mychoice}. great choice!!")

st.success(f"Thanks for using {mychoice}")

st.success("Thanks for using our service")


# displaying structured data

df = pd.DataFrame(np.random.randn(50, 20), columns=("col %d" % i for i in range(20)))
st.dataframe(df, height=300, use_container_width=True)  # Scrollable container

st.table(df.head(5))  # Shows exactly 5 rows, no scrollbars.

model_config = {"layers": 4, "dropout": 0.2, "optimizer": "Adam"}
st.json(model_config)


col1, col2, col3 = st.columns(3)

col1.metric("Temperature", "70 °F", "1.2 °F")
col2.metric("Wind", "9 mph", "-8%")  # Red arrow down
col3.metric("Humidity", "86%", "4%")  # Green arrow up


# displaying charts

chart_data = pd.DataFrame(np.random.randn(20, 3), columns=["a", "b", "c"])

st.line_chart(chart_data)
st.bar_chart(chart_data)
st.area_chart(chart_data)
