import sqlite3

conn = sqlite3.connect("youtube_data.db")
cursor = conn.cursor()

companies = [

('C001','Google',2500000,500,80000000,6.2),
('C002','Infosys',900000,300,25000000,4.5),
('C003','Microsoft',3000000,600,90000000,6.8),
('C004','Amazon',2200000,450,70000000,5.9),
('C005','TCS',800000,280,20000000,4.1)

]

cursor.executemany(
"INSERT INTO channels VALUES(?,?,?,?,?,?)",
companies
)

conn.commit()
conn.close()

print("Company Channels Inserted")