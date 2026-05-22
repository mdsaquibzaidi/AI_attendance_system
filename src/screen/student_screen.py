import streamlit as st

def student_screen():
    st.header('Student Screen')

    if st.button("back to home screen"):
        st.session_state['login_type'] = None
        st.rerun()