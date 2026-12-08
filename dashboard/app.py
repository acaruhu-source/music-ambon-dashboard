
import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import os

st.set_page_config(page_title="Ambon Music Intelligence", layout="wide")
st.title("🎵 Ambon Music Intelligence")

db_path = "ambon-music-intelligence/data/processed/ambon_music.db"

if os.path.exists(db_path):
    con = sqlite3.connect(db_path)
    df = pd.read_sql("SELECT * FROM lagu", con)
    con.close()

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Lagu", len(df))
    col2.metric("Total Pencipta", df["pencipta"].nunique())
    
    fig = px.histogram(df, x="tahun", title="Jumlah Lagu per Tahun")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Katalog Lagu")
    search = st.text_input("Cari Judul atau Pencipta:")
    if search:
        df_filtered = df[df['judul'].str.contains(search, case=False) | df['pencipta'].str.contains(search, case=False)]
    else:
        df_filtered = df
    st.dataframe(df_filtered[["id_asli", "judul", "pencipta", "tahun"]])
else:
    st.error("Database tidak ditemukan. Pastikan file ambon_music.db ada.")
