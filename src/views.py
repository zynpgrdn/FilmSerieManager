import uuid
import os.path
import pandas as pd
import streamlit as st
import src.database as db



def list_page():
    st.header("What I Watched?")
    izlediklerim = db.get_watched()

    if izlediklerim:
        df = pd.DataFrame(izlediklerim, columns=("id","name", "genre", "year", "imdb","img"))
        for idx, row in df.iterrows():
            cards(row,idx+1)
    else:
        st.warning("No registration here. ")

def cards(series_item,number):
    with st.container(border=True):
        c0,c1, c2 = st.columns([.05,.3,.65])
        izlediklerim = db.get_watched()
        c0.title(number)
        c1.image(series_item[5])
        with c2:
            st.title(series_item[1])
            st.write(series_item[2])
            st.write(series_item[3])
            st.write(f"{series_item[4]}⭐")

def manage_cards(series_item,number):
    with st.container(border=True):
        c0, c1, c2,c3  = st.columns([.05, .3, .55,.1])
        izlediklerim = db.get_watched()
        c0.title(number)
        c1.image(series_item[5])
        with c2:
            st.title(series_item[1])
            st.write(series_item[2])
            st.write(series_item[3])
            st.write(f"{series_item[4]}⭐")

        if c3.button("🗑️",key=f"delete {series_item['name']}"):
            db.delete(series_item["id"])
            st.rerun()



def manage_page():
    st.subheader("What did I watch?", divider=True)
    with st.form("Add_From", True, enter_to_submit=False):
        c1, c2, c3, c4 = st.columns(4)
        name = c1.text_input("Name: *")
        genres = ["Serie", "Film"]
        genre = c2.radio("Options: *", options=genres)
        year = c3.text_input("Year:")
        imdb = c4.text_input("imdb: ")
        img = st.file_uploader("Poster: *")
        if st.form_submit_button("Add", type="primary", use_container_width=True):
            if name and genre and img:
                if name and genre and img:
                    extension = os.path.splitext(img.name)[1]
                    filename = f"{uuid.uuid4()}{extension}"
                    img_path = os.path.join("src", "img", filename)
                    with open(img_path, "wb") as f:
                        f.write(img.getbuffer())
                    # Veritabanına kaydet ve sayfayı yenile
                    db.add(name, genre, year, imdb, img_path)
                    st.rerun()
            else:
                st.warning("Please write necessery informations.")

    st.write("What I Watched?")
    izledikleri = db.get_watched()

    if izledikleri:
        df = pd.DataFrame(izledikleri, columns=("id","name", "genre", "year", "imdb","img"))
        for idx, row in df.iterrows():
            manage_cards(row,idx+1)

    else:
        st.warning("No registration here. ")
