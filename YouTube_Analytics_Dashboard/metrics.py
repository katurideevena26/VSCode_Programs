import pandas as pd
from database import get_engine

engine = get_engine()

# ---------------------------------------------------------
# Load videos table once
# ---------------------------------------------------------
def load_videos():
    return pd.read_sql("SELECT * FROM videos", engine)


# ---------------------------------------------------------
# Engagement Rate %
# ---------------------------------------------------------
def add_engagement_rate(df):
    df["engagement_rate"] = ((df["likes"] + df["comments"]) / df["view_count"]) * 100
    return df


# ---------------------------------------------------------
# Avg Views Per Video
# ---------------------------------------------------------
def avg_views(df):
    return df["view_count"].mean()


# ---------------------------------------------------------
# Subscriber to View Ratio
# ---------------------------------------------------------
def subscriber_view_ratio(df, subscribers):
    return df["view_count"].sum() / subscribers


# ---------------------------------------------------------
# Content Performance Score
# Formula = weighted score
# ---------------------------------------------------------
def performance_score(df):
    df["score"] = (
        df["view_count"]*0.5 +
        df["likes"]*0.3 +
        df["comments"]*0.2
    )
    return df


# ---------------------------------------------------------
# Top Performing Categories
# ---------------------------------------------------------
def top_categories(df):
    return df.groupby("category")["view_count"].mean().sort_values(ascending=False)


# ---------------------------------------------------------
# Optimal Posting Time
# ---------------------------------------------------------
def optimal_post_time(df):
    df["hour"] = pd.to_datetime(df["published_at"]).dt.hour
    return df.groupby("hour")["view_count"].mean().idxmax()


# ---------------------------------------------------------
# Benchmark vs Channel Average
# ---------------------------------------------------------
def performance_vs_avg(df):
    avg = df["view_count"].mean()
    df["performance_label"] = df["view_count"].apply(
        lambda x: "High Performer" if x > avg else "Average"
    )
    return df