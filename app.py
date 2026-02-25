import streamlit as st
from src import database, views

def main ():
    st.set_page_config("What I Watched?","🎥")
    database.get_ready()

    st.sidebar.title("Choose",)
    secim =st.sidebar.radio("Select Your Role:",["I want see my series", "I add something"])
    if secim == "I want see my series":
        views.list_page()
    elif secim == "I add something":
        views.manage_page()

if __name__ == "__main__":
    main()


