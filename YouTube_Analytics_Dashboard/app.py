import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="YouTube Pro Dash", layout="wide")

st.title("📊 YouTube Pro Dash")

# ---------------- DATABASE CONNECTION ----------------
engine = create_engine("sqlite:///youtube.db")

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙ Controls")

channels = pd.read_sql("SELECT channel_name FROM channels", engine)

selected_channels = st.sidebar.multiselect(
    "Pick Channels to Compare",
    channels["channel_name"]
)

start_date = st.sidebar.date_input("Start Date")
end_date = st.sidebar.date_input("End Date")

run = st.sidebar.button("🚀 Run Analysis")

# ---------------- FUNCTION ----------------
def get_data(channel):
    query = f"""
    SELECT *
    FROM videos
    WHERE channel_name='{channel}'
    """
    return pd.read_sql(query, engine)

# ---------------- MAIN ----------------
if run:

    # ================= COMPARISON =================
    st.header("⚖ Creator Comparison")

    cols = st.columns(len(selected_channels))

    for i, ch in enumerate(selected_channels):

        df = get_data(ch)

        subs = df["subscribers"].iloc[0]
        views = df["views"].sum()
        videos = len(df)

        with cols[i]:
            st.subheader(ch)
            st.metric("Subscribers", f"{subs:,}")
            st.metric("Total Views", f"{views:,}")
            st.metric("Videos", videos)

    st.divider()

    # ================= KPI SECTION =================
    st.header("💎 Key Performance Indicators")

    if selected_channels:

        df = get_data(selected_channels[0])

        engagement = ((df["likes"] + df["comments"]).sum() / df["views"].sum()) * 100
        avg_views = df["views"].mean()
        score = (engagement * avg_views) / 1000
        ratio = df["subscribers"].iloc[0] / df["views"].sum()

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Engagement Rate", f"{engagement:.2f}%")
        c2.metric("Content Score", f"{score:.0f}")
        c3.metric("Subs/View Ratio", f"{ratio:.3f}")
        c4.metric("Avg Views", f"{avg_views:.0f}")

    st.divider()

    # ================= TOP VIDEOS =================
    st.header("🏆 Top Performing Videos")

    df["performance_score"] = df["views"] + df["likes"] * 5 + df["comments"] * 10

    top = df.sort_values("performance_score", ascending=False).head(10)

    st.dataframe(
        top[["title", "performance_score", "views", "likes", "comments"]],
        use_container_width=True
    )

    st.divider()

    # ================= CHARTS =================
    st.header("📊 Engagement Charts")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            top,
            x="views",
            y="title",
            orientation="h",
            title="Top Viewed Videos"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig2 = px.bar(
            top,
            x="likes",
            y="title",
            orientation="h",
            title="Top Liked Videos"
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.divider()

    # ================= UPLOAD ANALYSIS =================
    st.header("📅 Upload Schedule Analysis")

    df["date"] = pd.to_datetime(df["published_date"])
    df["month"] = df["date"].dt.month
    df["day"] = df["date"].dt.day_name()

    col1, col2 = st.columns(2)

    with col1:
        month = df["month"].value_counts().reset_index()
        fig = px.pie(month, values="count", names="month", title="Uploads by Month")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        day = df["day"].value_counts().reset_index()
        fig = px.bar(day, x="day", y="count", title="Uploads by Day")
        st.plotly_chart(fig, use_container_width=True)