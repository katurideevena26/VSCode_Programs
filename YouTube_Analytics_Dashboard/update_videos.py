import sqlite3

conn = sqlite3.connect("youtube.db")

cursor = conn.cursor()

cursor.execute("""
UPDATE videos
SET video_id='kqtD5dpn9C8'
WHERE title='Python Tutorial'
""")

cursor.execute("""
UPDATE videos
SET video_id='HXV3zeQKqGY'
WHERE title='SQL Basics'
""")

cursor.execute("""
UPDATE videos
SET video_id='JMUxmLyrhSk'
WHERE title='AI Intro'
""")

conn.commit()

print("Videos Updated")