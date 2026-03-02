import sqlite3

conn = sqlite3.connect("youtube_data.db")
cursor = conn.cursor()

videos = [

('V1','Google','Google AI Explained',500000,20000,1500,
'https://img.youtube.com/vi/JMUxmLyrhSk/hqdefault.jpg'),

('V2','Infosys','Infosys Careers',150000,6000,300,
'https://img.youtube.com/vi/ysz5S6PUM-U/hqdefault.jpg'),

('V3','Microsoft','Microsoft AI',600000,25000,1800,
'https://img.youtube.com/vi/aircAruvnKk/hqdefault.jpg'),

('V4','Amazon','AWS Cloud Intro',500000,21000,1400,
'https://img.youtube.com/vi/ulprqHHWlng/hqdefault.jpg'),

('V5','TCS','TCS Digital Services',110000,4500,200,
'https://img.youtube.com/vi/tgbNymZ7vqY/hqdefault.jpg')

]

cursor.executemany(
"INSERT INTO videos VALUES(?,?,?,?,?,?,?)",
videos
)

conn.commit()
conn.close()

print("Company Videos Inserted")