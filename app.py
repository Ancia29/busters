import streamlit as st
from streamlit_option_menu import option_menu
with st.sidebar:
    menu = option_menu(
        menu_title="anci",
        options=["home", "about", "contact"]
    )
if menu == "home":
    st.title("welcome to vinsup")
    col1,col2 = st.columns(2)
    with col1:
        st.image("https://img.freepik.com/premium-photo/village-river-bank-sunset_865967-472868.jpg")
        st.text_input("name")
        st.text_input("age")
    with col2:    
        st.write("ffhiuehfshfjsfuhsididiuadns dhusdud dhd dudhisdnudw duddsadddbdudadnejins")
        st.text_input("email")
        st.text_input("address")
elif menu == "about":
    st.title("about vinsup")
elif menu == "contact":
    st.title("contact vinsup")
