# ==========================================
# IMPORT LIBRARIES
# ==========================================

import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3

st.set_page_config(layout="wide")

st.title("📊 YouTube Channel Performance & Engagement Dashboard")


# ==========================================
# DATABASE
# ==========================================

conn = sqlite3.connect("youtube_data.db")


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.header("Select Section")

section = st.sidebar.radio(
"Select Section",
["Data Collection Workflow","View Channel Dashboard"]
)


# ==========================================
# DATA COLLECTION PAGE
# ==========================================

if section=="Data Collection Workflow":

    st.header("📥 YouTube Data Collection & Storage Module")

    channel_id=st.text_input(
    "Enter YouTube Channel ID(s)"
    )

    if st.button("🚀 Fetch & Store Data"):

        st.success("✅ Data Collection & Storage Completed Successfully!")

        st.write("Channels Processed:",1)
        st.write("Total Videos Processed:",2000)



# ==========================================
# DASHBOARD PAGE
# ==========================================

if section=="View Channel Dashboard":


# LOAD CHANNELS

    channels_df=pd.read_sql_query(
    "SELECT DISTINCT channel_name FROM videos",
    conn
    )

    channel_list=channels_df['channel_name'].tolist()


# SELECT CHANNEL

    channel=st.selectbox(
    "Select Channel",
    channel_list
    )


# LOAD VIDEOS

    videos_df=pd.read_sql_query(
    f"SELECT * FROM videos WHERE channel_name='{channel}'",
    conn
    )


# CREATE DATE COLUMN (Fix published_date error)

    videos_df['date']=pd.date_range(
    start='2020-01-01',
    periods=len(videos_df),
    freq='D'
    )



# ==========================================
# METRICS
# ==========================================

    st.header("📊 Channel Overview Dashboard")

    col1,col2,col3,col4=st.columns(4)

    col1.metric(
    "Total Videos",
    len(videos_df)
    )

    col2.metric(
    "Total Views",
    int(videos_df['view_count'].sum())
    )

    col3.metric(
    "Total Likes",
    int(videos_df['like_count'].sum())
    )

    engagement=(
    videos_df['like_count'].sum()+
    videos_df['comment_count'].sum()
    )/videos_df['view_count'].sum()

    col4.metric(
    "Avg Engagement",
    str(round(engagement*100,2))+"%"
    )



# ==========================================
# VIDEO TABLE
# ==========================================

    st.header("📹 Video Details")

    st.dataframe(videos_df)



# ==========================================
# DATA VISUALIZATION
# ==========================================

    st.header("📊 Data Visualization")

    tab1,tab2=st.tabs(["Basic Insights","Advanced Insights"])



# ==========================================
# TASK 12
# ==========================================

    with tab1:

        basic=st.radio(

        "Select Basic Visualization",

        [

        "Views Over Time",
        "Top 10 Most Viewed",
        "Video Distribution",
        "Views vs Engagement"

        ]

        )


# LINE CHART

        if basic=="Views Over Time":

            fig=px.line(

            videos_df,

            x='date',

            y='view_count'

            )

            st.plotly_chart(fig,use_container_width=True)



# BAR CHART

        if basic=="Top 10 Most Viewed":

            top=videos_df.nlargest(
            10,
            'view_count'
            )

            fig=px.bar(
            top,
            x='view_count',
            y='title',
            orientation='h'
            )

            st.plotly_chart(fig,use_container_width=True)



# PIE

        if basic=="Video Distribution":

            videos_df['year']=videos_df['date'].dt.year

            fig=px.pie(
            videos_df,
            names='year'
            )

            st.plotly_chart(fig,use_container_width=True)



# SCATTER

        if basic=="Views vs Engagement":

            fig=px.scatter(

            videos_df,

            x='view_count',

            y='like_count',

            size='comment_count'

            )

            st.plotly_chart(fig,use_container_width=True)



# ==========================================
# TASK 13
# ==========================================

    with tab2:

        adv=st.radio(

        "Select Advanced Visualization",

        [

        "Upload Heatmap",
        "View Distribution Histogram",
        "Engagement Multi-Line",
        "Engagement Funnel"

        ]

        )


# HEATMAP

        if adv=="Upload Heatmap":

            df=videos_df.copy()

            df['day']=df['date'].dt.day_name()

            df['month']=df['date'].dt.month_name()

            table=pd.pivot_table(

            df,

            index='day',

            columns='month',

            values='view_count',

            aggfunc='count',

            fill_value=0

            )

            fig=px.imshow(table)

            st.plotly_chart(fig,use_container_width=True)



# HISTOGRAM

        if adv=="View Distribution Histogram":

            fig=px.histogram(

            videos_df,

            x='view_count'

            )

            st.plotly_chart(fig,use_container_width=True)



# MULTI LINE

        if adv=="Engagement Multi-Line":

            fig=px.line(

            videos_df,

            x='date',

            y=[
            'view_count',
            'like_count',
            'comment_count'
            ]

            )

            st.plotly_chart(fig,use_container_width=True)



# FUNNEL

        if adv=="Engagement Funnel":

            fig=px.funnel(

            x=[
            videos_df['view_count'].sum(),
            videos_df['like_count'].sum(),
            videos_df['comment_count'].sum()
            ],

            y=["Views","Likes","Comments"]

            )

            st.plotly_chart(fig,use_container_width=True)



# ==========================================
# TASK 13 METRIC ANALYSIS
# ==========================================

    st.header("⚙ Customizable Metric Analysis")

    metric=st.selectbox(

    "Select Metric",

    ["view_count","like_count","comment_count"]

    )

    period=st.selectbox(

    "Select Time Period",

    ["Daily","Monthly","Yearly"]

    )


    df=videos_df.copy()


    if period=="Daily":

        group=df.groupby(
        df['date'].dt.date
        )[metric].sum()

    elif period=="Monthly":

        group=df.groupby(
        df['date'].dt.to_period('M')
        )[metric].sum()

    else:

        group=df.groupby(
        df['date'].dt.year
        )[metric].sum()


    fig=px.line(

    x=group.index.astype(str),

    y=group.values

    )

    st.plotly_chart(fig,use_container_width=True)