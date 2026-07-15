import pandas as pd
from sqlalchemy import text
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

from database.connection import engine


analyzer = SentimentIntensityAnalyzer()


def ensure_comment_sentiment_columns(conn):
    conn.execute(text("""
        ALTER TABLE comments
            ADD COLUMN IF NOT EXISTS sentiment_score NUMERIC,
            ADD COLUMN IF NOT EXISTS sentiment_label VARCHAR(20),
            ADD COLUMN IF NOT EXISTS sentiment_analyzed_at TIMESTAMPTZ;
    """))


def create_sentiment_table(conn):
    query = text("""
    CREATE TABLE IF NOT EXISTS video_sentiment (
        video_id VARCHAR(50) PRIMARY KEY,
        total_comments_analyzed INTEGER,
        positive_comments INTEGER,
        neutral_comments INTEGER,
        negative_comments INTEGER,
        positive_ratio FLOAT,
        neutral_ratio FLOAT,
        negative_ratio FLOAT,
        avg_sentiment_score FLOAT,
        updated_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
    );
    """)
    conn.execute(query)


def classify_sentiment(score):
    if score >= 0.05:
        return "positive"
    if score <= -0.05:
        return "negative"
    return "neutral"


def score_text(text_value):
    return analyzer.polarity_scores(str(text_value or ""))["compound"]


def add_sentiment_to_comments(comments):
    scored_comments = []

    for comment in comments:
        scored_comment = dict(comment)
        score = score_text(scored_comment.get("comment_text"))
        scored_comment["sentiment_score"] = score
        scored_comment["sentiment_label"] = classify_sentiment(score)
        scored_comments.append(scored_comment)

    return scored_comments


def fetch_comments(conn):
    query = text("""
    SELECT
        video_id,
        comment_text,
        sentiment_score,
        sentiment_label
    FROM comments
    WHERE comment_text IS NOT NULL
      AND TRIM(comment_text) <> '';
    """)
    return pd.read_sql(query, conn)


def analyze_sentiment(df):
    df = df.copy()

    missing_scores = df["sentiment_score"].isna()
    df.loc[missing_scores, "sentiment_score"] = df.loc[
        missing_scores,
        "comment_text"
    ].apply(score_text)

    missing_labels = df["sentiment_label"].isna()
    df.loc[missing_labels, "sentiment_label"] = df.loc[
        missing_labels,
        "sentiment_score"
    ].apply(classify_sentiment)

    df["sentiment_label"] = df["sentiment_label"].fillna(
        df["sentiment_score"].apply(classify_sentiment)
    )

    summary = df.groupby("video_id").agg(
        total_comments_analyzed=("comment_text", "count"),
        positive_comments=("sentiment_label", lambda x: (x == "positive").sum()),
        neutral_comments=("sentiment_label", lambda x: (x == "neutral").sum()),
        negative_comments=("sentiment_label", lambda x: (x == "negative").sum()),
        avg_sentiment_score=("sentiment_score", "mean")
    ).reset_index()

    summary["positive_ratio"] = summary["positive_comments"] / summary["total_comments_analyzed"]
    summary["neutral_ratio"] = summary["neutral_comments"] / summary["total_comments_analyzed"]
    summary["negative_ratio"] = summary["negative_comments"] / summary["total_comments_analyzed"]

    return summary


def save_sentiment_summary(conn, summary_df):
    query = text("""
    INSERT INTO video_sentiment (
        video_id,
        total_comments_analyzed,
        positive_comments,
        neutral_comments,
        negative_comments,
        positive_ratio,
        neutral_ratio,
        negative_ratio,
        avg_sentiment_score,
        updated_at
    )
    VALUES (
        :video_id,
        :total_comments_analyzed,
        :positive_comments,
        :neutral_comments,
        :negative_comments,
        :positive_ratio,
        :neutral_ratio,
        :negative_ratio,
        :avg_sentiment_score,
        CURRENT_TIMESTAMP
    )
    ON CONFLICT (video_id)
    DO UPDATE SET
        total_comments_analyzed = EXCLUDED.total_comments_analyzed,
        positive_comments = EXCLUDED.positive_comments,
        neutral_comments = EXCLUDED.neutral_comments,
        negative_comments = EXCLUDED.negative_comments,
        positive_ratio = EXCLUDED.positive_ratio,
        neutral_ratio = EXCLUDED.neutral_ratio,
        negative_ratio = EXCLUDED.negative_ratio,
        avg_sentiment_score = EXCLUDED.avg_sentiment_score,
        updated_at = CURRENT_TIMESTAMP;
    """)

    records = summary_df[
        [
            "video_id",
            "total_comments_analyzed",
            "positive_comments",
            "neutral_comments",
            "negative_comments",
            "positive_ratio",
            "neutral_ratio",
            "negative_ratio",
            "avg_sentiment_score"
        ]
    ].to_dict(orient="records")

    conn.execute(query, records)


def refresh_sentiment_summary():
    with engine.begin() as conn:
        ensure_comment_sentiment_columns(conn)
        create_sentiment_table(conn)
        comments_df = fetch_comments(conn)

        if comments_df.empty:
            return 0

        sentiment_summary = analyze_sentiment(comments_df)
        save_sentiment_summary(conn, sentiment_summary)

    return len(sentiment_summary)


def main():
    videos_analyzed = refresh_sentiment_summary()

    if videos_analyzed == 0:
        print("No comments found in the database.")
        return

    print("Sentiment analysis completed successfully.")
    print(f"Videos analyzed: {videos_analyzed}")


if __name__ == "__main__":
    main()


