import os
import logging

from config.settings import CHANNEL_ID

from src.youtube.channel_extractor import (
    get_channel_details
)

from src.youtube.video_extractor import (
    get_video_ids,
    get_video_details
)

from src.youtube.comment_extractor import (
    get_comments
)

from src.loaders.load_channel import (
    insert_channel
)

from src.loaders.load_videos import (
    insert_videos
)

from src.loaders.load_comments import (
    insert_comments
)

from src.sentiment.sentiment_analysis import (
    add_sentiment_to_comments,
    refresh_sentiment_summary
)

from src.features.engagement_features import (
    build_engagement_features
)

from src.loaders.load_video_features import (
    insert_video_features
)

os.makedirs("data/logs", exist_ok=True)
logging.basicConfig(
    filename="data/logs/etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    try:

        logging.info("ETL STARTED")

        channel_id = CHANNEL_ID

        print(f"\nUsing Channel ID: {channel_id}")
        logging.info(f"Channel ID: {channel_id}")

        if not channel_id:
            raise ValueError(
                "CHANNEL_ID is missing. Add it to your .env file."
            )

        channel_result = get_channel_details(channel_id)

        if not channel_result:
            raise ValueError(
                f"No channel details found for CHANNEL_ID={channel_id}"
            )

        channel, playlist_id = channel_result

        insert_channel(channel)

        print("\nChannel saved successfully.")
        logging.info("Channel inserted")

        video_ids = get_video_ids(playlist_id)

        print(f"\nFound {len(video_ids)} videos.")
        logging.info(f"Videos found: {len(video_ids)}")

        videos = get_video_details(video_ids)

        insert_videos(videos)

        print(f"{len(videos)} videos inserted.")
        logging.info("Videos inserted")

        total_comments = 0
        MAX_COMMENTS_PER_VIDEO = 300  # safety limit to avoid quota issues

        for i, video in enumerate(videos):

            try:
                comments = get_comments(video["video_id"])

                # LIMIT COMMENTS (stability + quota safety)
                comments = comments[:MAX_COMMENTS_PER_VIDEO]

                if comments:
                    comments = add_sentiment_to_comments(comments)
                    insert_comments(comments)
                    total_comments += len(comments)

                print(f"Processed video {i+1}/{len(videos)}")

            except Exception as e:
                logging.error(
                    f"Error in video {video['video_id']}: {e}"
                )
                continue

        print(f"\n{total_comments} comments inserted.")
        logging.info(f"Comments inserted: {total_comments}")

        print("\nRefreshing sentiment summary...")
        sentiment_rows = refresh_sentiment_summary()
        print(f"{sentiment_rows} sentiment summary rows inserted/updated.")
        logging.info(f"Sentiment summaries refreshed: {sentiment_rows}")

        print("\nGenerating feature table...")

        feature_df = build_engagement_features()

        insert_video_features(feature_df)

        print(
            f"{len(feature_df)} feature rows inserted/updated."
        )

        print("\nETL Completed Successfully.")
        logging.info("ETL COMPLETED")

    except Exception as e:

        logging.exception("ETL FAILED")

        print("\n========== ERROR ==========")
        print(e)
        print("===========================\n")

        raise


if __name__ == "__main__":
    main()
