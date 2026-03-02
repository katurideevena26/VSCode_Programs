from googleapiclient.discovery import build

API_KEY = "AIzaSyCDuO8I4ifblXErKtky126r4fS1kal3nG0"

def get_channel(channel_id):
    youtube = build("youtube", "v3", developerKey=API_KEY)

    request = youtube.channels().list(
        part="snippet,statistics",
        id=channel_id
    )
    response = request.execute()

    item = response["items"][0]

    channel_data = {
        "channel_id": channel_id,
        "channel_title": item["snippet"]["title"],
        "subscribers": int(item["statistics"]["subscriberCount"]),
        "total_views": int(item["statistics"]["viewCount"]),
        "total_videos": int(item["statistics"]["videoCount"])
    }

    return channel_data
