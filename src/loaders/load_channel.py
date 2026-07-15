from database.connection import engine
from sqlalchemy import text


def insert_channel(channel):

    query = text("""

        INSERT INTO channel (

            channel_id,
            channel_name,
            description,
            subscriber_count,
            total_views,
            total_videos

        )

        VALUES (

            :channel_id,
            :channel_name,
            :description,
            :subscriber_count,
            :total_views,
            :total_videos

        )

        ON CONFLICT (channel_id)

        DO UPDATE SET

        channel_name = EXCLUDED.channel_name,
        description = EXCLUDED.description,
        subscriber_count = EXCLUDED.subscriber_count,
        total_views = EXCLUDED.total_views,
        total_videos = EXCLUDED.total_videos,
        updated_at = CURRENT_TIMESTAMP

    """)

    with engine.begin() as conn:

        conn.execute(
            query,
            channel
        )

    print("Channel loaded: 1")
