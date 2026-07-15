from database.connection import engine
from sqlalchemy import text


def insert_videos(videos):

    query = text("""
        INSERT INTO videos (
            video_id,
            channel_id,
            title,
            description,
            published_at,
            duration,
            view_count,
            like_count,
            comment_count,
            category_id,
            tags,
            thumbnail_url
        )
        VALUES (
            :video_id,
            :channel_id,
            :title,
            :description,
            :published_at,
            :duration,
            :view_count,
            :like_count,
            :comment_count,
            :category_id,
            :tags,
            :thumbnail_url
        )
        ON CONFLICT (video_id)
        DO UPDATE SET
            channel_id = EXCLUDED.channel_id,
            title = EXCLUDED.title,
            description = EXCLUDED.description,
            published_at = EXCLUDED.published_at,
            duration = EXCLUDED.duration,
            view_count = EXCLUDED.view_count,
            like_count = EXCLUDED.like_count,
            comment_count = EXCLUDED.comment_count,
            category_id = EXCLUDED.category_id,
            tags = EXCLUDED.tags,
            thumbnail_url = EXCLUDED.thumbnail_url,
            updated_at = CURRENT_TIMESTAMP
    """)

    with engine.begin() as conn:

        result = conn.execute(query, videos)

        print("Videos loaded:", len(videos))
        print("Rows affected:", result.rowcount)
