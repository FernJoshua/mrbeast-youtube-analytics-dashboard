import pandas as pd


def add_sentiment_features(comments_df):

    """
    Expected input:
    comments_df columns:
    - video_id
    - sentiment_score (range -1 to +1)
    """

    # Group sentiment at video level
    sentiment_summary = comments_df.groupby("video_id").agg(
        avg_sentiment=("sentiment_score", "mean"),
        sentiment_std=("sentiment_score", "std"),
        positive_ratio=("sentiment_score", lambda x: (x > 0).mean()),
        negative_ratio=("sentiment_score", lambda x: (x < 0).mean()),
        comment_count=("sentiment_score", "count")
    ).reset_index()

    # Fill missing std values
    sentiment_summary["sentiment_std"] = sentiment_summary["sentiment_std"].fillna(0)

    return sentiment_summary