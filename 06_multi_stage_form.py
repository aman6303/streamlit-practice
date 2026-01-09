import streamlit as st

if "step" not in st.session_state:
    st.session_state.step = 1

if st.session_state.step == 1:
    st.header("Step 1: Identity")
    name = st.text_input("Name")
    if st.button("Next"):
        st.session_state.name = name  # Save data
        st.session_state.step = 2  # Advance step
        st.rerun()  # Force immediate refresh

elif st.session_state.step == 2:
    st.header("Step 2: Contact")
    email = st.text_input("Email")
    if st.button("Next"):
        st.session_state.email = email
        st.session_state.step = 3
        st.rerun()

elif st.session_state.step == 3:
    st.header("Summary")
    st.write(f"Name: {st.session_state.name}")
    st.write(f"Email: {st.session_state.email}")
    if st.button("Restart"):
        st.session_state.step = 1
        st.rerun()
