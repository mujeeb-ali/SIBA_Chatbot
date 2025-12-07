import streamlit as st

st.set_page_config(
    page_title="Test Sidebar",
    initial_sidebar_state="expanded"
)

st.title("Main Content")
st.write("If you see a sidebar on the left, it's working!")

with st.sidebar:
    st.header("💬 Sidebar Test")
    st.button("Test Button 1")
    st.button("Test Button 2")
    st.write("This is the sidebar content")
