from database.connection import engine
from sqlalchemy import text


def insert_video_features(df):

    query = text("""

        INSERT INTO video_features (

            video_id,
            engagement_density,
            likes_per_1k_views,
            comments_per_1k_views,
            like_comment_ratio,
            video_age_days,
            views_per_day,
            virality_score

        )

        VALUES (

            :video_id,
            :engagement_density,
            :likes_per_1k_views,
            :comments_per_1k_views,
            :like_comment_ratio,
            :video_age_days,
            :views_per_day,
            :virality_score

        )

        ON CONFLICT (video_id)

        DO UPDATE SET

            engagement_density = EXCLUDED.engagement_density,
            likes_per_1k_views = EXCLUDED.likes_per_1k_views,
            comments_per_1k_views = EXCLUDED.comments_per_1k_views,
            like_comment_ratio = EXCLUDED.like_comment_ratio,
            video_age_days = EXCLUDED.video_age_days,
            views_per_day = EXCLUDED.views_per_day,
            virality_score = EXCLUDED.virality_score,
            updated_at = CURRENT_TIMESTAMP

    """)

    if df.empty:
        print("No feature rows to load.")
        return

    records = df.to_dict(orient="records")

    with engine.begin() as conn:
        conn.execute(query, records)
