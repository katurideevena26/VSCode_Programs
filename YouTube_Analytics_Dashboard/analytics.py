import streamlit as st
import pandas as pd
from db_connection import get_connection

conn=get_connection()

def show_analytics():

    st.title("📊 Video Analytics")

    df=pd.read_sql("SELECT * FROM videos",conn)


    view_col=None
    like_col=None
    title_col=None
    date_col=None


    for col in df.columns:

        if "view" in col.lower():
            view_col=col

        if "like" in col.lower():
            like_col=col

        if "title" in col.lower():
            title_col=col

        if "date" in col.lower():
            date_col=col



    st.header("Top Performing Videos")

    top=df.sort_values(view_col,ascending=False).head(10)

    st.dataframe(
        top,
        use_container_width=True
    )


    st.markdown("---")


    col1,col2=st.columns(2)


    with col1:

        st.subheader("Top Viewed Videos")

        st.bar_chart(
        top.set_index(title_col)[view_col]
        )


    with col2:

        st.subheader("Top Liked Videos")

        if like_col:

            st.bar_chart(
            top.set_index(title_col)[like_col]
            )


    st.markdown("---")


    if date_col:

        st.header("Upload Trend")

        df[date_col]=pd.to_datetime(df[date_col])

        trend=df[date_col].value_counts().sort_index()

        st.line_chart(trend)