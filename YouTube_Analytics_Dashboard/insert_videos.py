import sqlite3

conn = sqlite3.connect("youtube_data.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO videos VALUES(
'V001',
'Tech Channel',
'Python Tutorial',
20000,
500,
40,
'https://img.youtube.com/vi/kqtD5dpn9C8/hqdefault.jpg'
)
""")

cursor.execute("""
INSERT INTO videos VALUES(
'V002',
'Tech Channel',
'SQL Tutorial',
15000,
400,
30,
'https://img.youtube.com/vi/7S_tz1z_5bA/hqdefault.jpg'
)
""")

cursor.execute("""
INSERT INTO videos VALUES(
'V003',
'Coding Channel',
'Learn Python Fast',
30000,
800,
60,
'https://img.youtube.com/vi/_uQrJ0TkZlc/hqdefault.jpg'
)
""")

conn.commit()
conn.close()

print("Videos Inserted")