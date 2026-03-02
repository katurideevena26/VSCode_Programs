import pandas as pd
from db_connection import get_connection

conn=get_connection()

def get_channels():

    return pd.read_sql("SELECT * FROM channels",conn)


def get_channel_metrics(channel):

    df=pd.read_sql("SELECT * FROM channels",conn)

    return df[df['name']==channel]