from database.connection import engine
from sqlalchemy import text


def ensure_comment_sentiment_columns(conn):
    conn.execute(text("""
        ALTER TABLE comments
            ADD COLUMN IF NOT EXISTS sentiment_score NUMERIC,
            ADD COLUMN IF NOT EXISTS sentiment_label VARCHAR(20),
            ADD COLUMN IF NOT EXISTS sentiment_analyzed_at TIMESTAMPTZ;
    """))


def insert_comments(comments):

    query = text("""
        INSERT INTO comments (
            comment_id,
            video_id,
            author_name,
            comment_text,
            like_count,
            published_at,
            sentiment_score,
            sentiment_label,
            sentiment_analyzed_at
        )
        VALUES (
            :comment_id,
            :video_id,
            :author_name,
            :comment_text,
            :like_count,
            :published_at,
            :sentiment_score,
            :sentiment_label,
            CURRENT_TIMESTAMP
        )
        ON CONFLICT (comment_id)
        DO UPDATE SET
            video_id = EXCLUDED.video_id,
            author_name = EXCLUDED.author_name,
            comment_text = EXCLUDED.comment_text,
            like_count = EXCLUDED.like_count,
            published_at = EXCLUDED.published_at,
            sentiment_score = EXCLUDED.sentiment_score,
            sentiment_label = EXCLUDED.sentiment_label,
            sentiment_analyzed_at = EXCLUDED.sentiment_analyzed_at,
            updated_at = CURRENT_TIMESTAMP
    """)

    with engine.begin() as conn:
        ensure_comment_sentiment_columns(conn)
        result = conn.execute(query, comments)

        print("Comments received:", len(comments))
        print("Rows inserted:", result.rowcount)
