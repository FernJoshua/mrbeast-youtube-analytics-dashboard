import logging
import os

from src.features.engagement_features import build_engagement_features
from src.loaders.load_video_features import insert_video_features
from src.sentiment.sentiment_analysis import refresh_sentiment_summary


os.makedirs("data/logs", exist_ok=True)
logging.basicConfig(
    filename="data/logs/etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    try:
        logging.info("FEATURE REFRESH STARTED")
        print("\nRefreshing dashboard feature table...")

        sentiment_rows = refresh_sentiment_summary()
        print(f"{sentiment_rows} sentiment summary rows inserted/updated.")

        feature_df = build_engagement_features()
        insert_video_features(feature_df)

        print(
            f"{len(feature_df)} feature rows inserted/updated."
        )
        print("\nFeature refresh completed successfully.")
        logging.info("FEATURE REFRESH COMPLETED")

    except Exception:
        logging.exception("FEATURE REFRESH FAILED")
        raise


if __name__ == "__main__":
    main()
