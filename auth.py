import streamlit as st

def require_password():
    if st.session_state.get("authenticated"):
        return
    pwd = st.text_input("Enter access password", type="password", key="pwd_input")
    if pwd == st.secrets["APP_PASSWORD"]:
        st.session_state["authenticated"] = True
        st.rerun()
    elif pwd:
        st.error("Incorrect password.")
    st.stop()
