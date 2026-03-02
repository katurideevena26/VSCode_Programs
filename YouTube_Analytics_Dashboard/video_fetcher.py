import requests

API_KEY = "AIzaSyCDuO8I4ifblXErKtky126r4fS1kal3nG0"


# -------- CHANNEL DATA --------
def fetch_channel_data(channel_id):

    url = f"https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&id={channel_id}&key={API_KEY}"
    res = requests.get(url).json()

    item = res["items"][0]

    return {
        "channel_id": channel_id,
        "name": item["snippet"]["title"],
        "subscribers": int(item["statistics"]["subscriberCount"]),
        "views": int(item["statistics"]["viewCount"]),
        "videos": int(item["statistics"]["videoCount"])
    }


# -------- VIDEO DATA --------
def fetch_videos(channel_id):

    url = f"https://www.googleapis.com/youtube/v3/search?key={API_KEY}&channelId={channel_id}&part=snippet,id&order=date&maxResults=10"
    res = requests.get(url).json()

    videos = []

    for item in res["items"]:
        if item["id"]["kind"] == "youtube#video":

            videos.append({
                "video_id": item["id"]["videoId"],
                "channel_id": channel_id,
                "title": item["snippet"]["title"],
                "views": 0,
                "likes": 0,
                "comments": 0,
                "duration": 0,
                "published_at": item["snippet"]["publishedAt"]
            })

    return videos