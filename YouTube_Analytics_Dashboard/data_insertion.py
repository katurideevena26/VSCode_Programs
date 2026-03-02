import sqlite3

def insert_channel(data):
    conn = sqlite3.connect("youtube.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS channels(
    channel_id TEXT PRIMARY KEY,
    name TEXT,
    subscribers INTEGER,
    views INTEGER,
    videos INTEGER)
    """)

    cur.execute("INSERT OR REPLACE INTO channels VALUES(?,?,?,?,?)",
                (data["channel_id"], data["name"], data["subscribers"], data["views"], data["videos"]))

    conn.commit()
    conn.close()


def insert_videos(videos):
    conn = sqlite3.connect("youtube.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS videos(
    video_id TEXT PRIMARY KEY,
    channel_id TEXT,
    title TEXT,
    views INTEGER,
    likes INTEGER,
    comments INTEGER,
    duration INTEGER,
    published_at TEXT)
    """)

    for v in videos:
        cur.execute("INSERT OR REPLACE INTO videos VALUES(?,?,?,?,?,?,?,?)", tuple(v.values()))

    conn.commit()
    conn.close()

