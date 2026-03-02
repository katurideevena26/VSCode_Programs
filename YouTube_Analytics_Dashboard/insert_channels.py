import sqlite3

conn = sqlite3.connect("youtube_data.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO channels VALUES(
'CH001',
'Tech Channel',
10000,
150,
500000,
3.5
)
""")

cursor.execute("""
INSERT INTO channels VALUES(
'CH002',
'Coding Channel',
20000,
300,
900000,
4.2
)
""")

conn.commit()
conn.close()

print("Data Inserted Successfully")