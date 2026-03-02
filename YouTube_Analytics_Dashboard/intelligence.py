import streamlit as st
import pandas as pd
from db_connection import get_connection

conn = get_connection()

def show_intelligence():

    st.title("⭐ Star Videos")

    df = pd.read_sql("SELECT * FROM videos", conn)

    top = df[df['views']>0].sort_values(
        'views',
        ascending=False
    ).head(6)


    st.subheader("🏆 Top Videos")

    cols = st.columns(3)

    for i,row in top.iterrows():

        with cols[i%3]:

            video_id=row['video_id']

            thumbnail=f"https://img.youtube.com/vi/{video_id}/0.jpg"

            video_url=f"https://www.youtube.com/watch?v={video_id}"

            st.image(thumbnail,use_container_width=True)

            st.write(row['title'])

            st.caption(f"👁 {row['views']:,} views")

            st.video(video_url)