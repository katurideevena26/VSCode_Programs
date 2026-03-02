import sqlite3

conn = sqlite3.connect("youtube_data.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS videos(

video_id TEXT PRIMARY KEY,
channel_name TEXT,
title TEXT,
view_count INTEGER,
like_count INTEGER,
comment_count INTEGER,
thumbnail TEXT

)
""")

print("Videos Table Created")

conn.commit()
conn.close()