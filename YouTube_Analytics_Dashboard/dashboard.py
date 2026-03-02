import streamlit as st
from queries import get_channels,get_channel_metrics

def show_dashboard():

    st.title("📊 YouTube Analytics Dashboard")

    st.markdown("---")


    # Sidebar Controls
    st.sidebar.header("Channel Selection")

    channels=get_channels()

    names=channels['name']

    selected=st.sidebar.selectbox(
        "Select Channel",
        names
    )


    st.sidebar.header("Date Range")

    start=st.sidebar.date_input("Start Date")
    end=st.sidebar.date_input("End Date")


    # Load Data

    data=get_channel_metrics(selected)

    subs=int(data['subscribers'].values[0])
    views=int(data['views'].values[0])
    videos=int(data['videos'].values[0])


    engagement=round((subs/views)*100,3)


    st.header("Key Metrics")

    c1,c2,c3,c4=st.columns(4)


    c1.metric(
        "Subscribers",
        f"{subs:,}"
    )


    c2.metric(
        "Total Videos",
        videos
    )


    c3.metric(
        "Total Views",
        f"{views:,}"
    )


    c4.metric(
        "Engagement Rate",
        str(engagement)+"%"
    )


    st.markdown("---")


    st.header("Channel Information")

    col1,col2=st.columns(2)

    with col1:

        st.info(
        "Selected Channel: "+selected
        )

    with col2:

        st.info(
        "Date Range: "+str(start)+" to "+str(end)
        )


    st.markdown("---")


    st.header("Channel Database")

    st.dataframe(
        channels,
        use_container_width=True
    )