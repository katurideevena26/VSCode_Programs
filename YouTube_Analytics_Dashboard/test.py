import sqlite3
import pandas as pd

conn = sqlite3.connect("youtube.db")

query="SELECT * FROM channels"

data=pd.read_sql(query,conn)

print(data.columns)