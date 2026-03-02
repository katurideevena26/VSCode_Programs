import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///youtube.db")

def process_all():

    df = pd.read_sql("SELECT * FROM videos", engine)

    # engagement
    df["engagement"] = ((df["likes"] + df["comments"]) / df["views"]) * 100

    # score
    df["score"] = df["views"]*0.5 + df["likes"]*0.3 + df["comments"]*0.2

    # benchmark
    avg = df["views"].mean()
    df["performance"] = df["views"].apply(
        lambda x: "Above Average" if x > avg else "Below Average"
    )

    return df