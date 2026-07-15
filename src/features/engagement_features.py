import numpy as np
import pandas as pd

from database.connection import engine
from sqlalchemy import text


def load_video_dataset():

    query = text("""
        SELECT
            video_id,
            title,
            published_at,
            view_count,
            like_count,
            comment_count
        FROM videos
    """)

    with engine.connect() as conn:
        df = pd.read_sql(query, conn)

    return df


def add_engagement_features(df):

    df["view_count"] = df["view_count"].astype(float)
    df["like_count"] = df["like_count"].astype(float)
    df["comment_count"] = df["comment_count"].astype(float)

    views = df["view_count"].replace(0, 1)
    likes = df["like_count"]
    comments = df["comment_count"]

    df["engagement_density"] = (
        (likes + comments) / views
    )

    df["likes_per_1k_views"] = (
        (likes / views) * 1000
    )

    df["comments_per_1k_views"] = (
        (comments / views) * 1000
    )

    df["like_comment_ratio"] = (
        likes / comments.replace(0, 1)
    )

    return df


def add_virality_score(df, alpha=2.0, beta=3.0):

    df["log_views"] = np.log1p(df["view_count"])

    raw_score = (

        df["log_views"]

        + alpha * df["engagement_density"]

        + beta * df["comments_per_1k_views"]

    )

    df["virality_score"] = np.where(
        df["view_count"] > 0,
        raw_score,
        0
    )

    df["virality_score"] = (
        df["virality_score"]
        .replace([np.inf, -np.inf], 0)
        .fillna(0)
    )

    return df


def add_time_features(df):

    df["published_at"] = pd.to_datetime(
        df["published_at"],
        utc=True,
        errors="coerce"
    )

    now = pd.Timestamp.now(tz="UTC")

    df["video_age_days"] = (
        (now - df["published_at"]).dt.total_seconds() / 86400
    )

    df["video_age_days"] = (
        df["video_age_days"].fillna(0).clip(lower=1)
    )

    df["views_per_day"] = (
        df["view_count"] / df["video_age_days"]
    )

    return df


def build_engagement_features():

    df = load_video_dataset()

    df = add_engagement_features(df)

    df = add_time_features(df)

    df = add_virality_score(df)

    return df[
        [
            "video_id",
            "engagement_density",
            "likes_per_1k_views",
            "comments_per_1k_views",
            "like_comment_ratio",
            "video_age_days",
            "views_per_day",
            "virality_score"
        ]
    ]


if __name__ == "__main__":

    df = build_engagement_features()

    print("\nTOP 10 VIRAL VIDEOS:\n")

    print(
        df.sort_values(
            "virality_score",
            ascending=False
        ).head(10)
    )

