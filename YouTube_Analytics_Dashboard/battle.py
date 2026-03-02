import streamlit as st
from queries import get_channels

def show_battle():

    st.title("⚔ Creator Comparison")

    channels=get_channels()

    names=channels['name']

    multi=st.multiselect(
    "Select Channels",
    names
    )

    if multi:

        comp=channels[channels['name'].isin(multi)]

        st.dataframe(comp)

        col1,col2=st.columns(2)

        with col1:
            st.subheader("Subscribers Battle")
            st.bar_chart(comp.set_index('name')['subscribers'])

        with col2:
            st.subheader("Views Battle")
            st.bar_chart(comp.set_index('name')['views'])