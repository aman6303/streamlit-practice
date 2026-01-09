# everytime user interact on browser script re run again

import streamlit as st
import random
import time

# This print statement runs in your backend terminal, not the browser.
# Watch your terminal every time you click a button in the app.
print(f"cript is running from the top! Time: {time.time()}")

st.title("he Streamlit Loop")

# We define a standard Python variable here.
# In a normal app, this would stay constant. In Streamlit, it regenerates.
random_val = random.randint(1, 1000)

st.write(f"### Random Number: {random_val}")
st.caption(
    "Notice how this number changes every time you interact with ANY widget below."
)

st.divider()

# Many beginners try to use a simple counter like this:
counter = 0
if st.button("Add 1 (Broken)"):
    counter += 1
    st.write(f"Counter is: {counter}")
# Why is it broken?
# Because every time you click, the script restarts, 'counter' is set back to 0
# and then incremented to 1. It will never reach 2.
