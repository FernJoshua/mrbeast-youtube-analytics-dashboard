from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent
INPUT_PATH = PROJECT_ROOT / "data" / "tableau_video_performance.csv"
OUTPUT_PATH = PROJECT_ROOT / "data" / "tableau_video_performance_clean.xlsx"

NUMERIC_COLUMNS = [
    "view_count",
    "like_count",
    "comment_count",
    "engagement_density",
    "likes_per_1k_views",
    "comments_per_1k_views",
    "like_comment_ratio",
    "video_age_days",
    "views_per_day",
    "virality_score",
    "total_comments_analyzed",
    "positive_comments",
    "neutral_comments",
    "negative_comments",
    "positive_ratio",
    "neutral_ratio",
    "negative_ratio",
    "avg_sentiment_score",
]

STORY_1_COLUMNS = [
    "video_id",
    "channel_name",
    "title",
    "published_at",
    "view_count",
    "like_count",
    "comment_count",
    "views_per_day",
    "virality_score",
    "total_comments_analyzed",
    "positive_comments",
    "negative_comments",
    "positive_ratio",
    "negative_ratio",
    "avg_sentiment_score",
]


def main():
    df = pd.read_csv(INPUT_PATH, encoding="utf-8-sig")

    missing = [column for column in STORY_1_COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Missing expected columns: {missing}")

    for column in NUMERIC_COLUMNS:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce").fillna(0)

    df["published_at"] = pd.to_datetime(
        df["published_at"],
        errors="coerce"
    ).dt.tz_localize(None)

    story_1 = df[STORY_1_COLUMNS].copy()
    top_10 = story_1.sort_values(
        "virality_score",
        ascending=False
    ).head(10)

    with pd.ExcelWriter(
        OUTPUT_PATH,
        engine="openpyxl",
        datetime_format="yyyy-mm-dd hh:mm:ss"
    ) as writer:
        story_1.to_excel(writer, index=False, sheet_name="story_1_data")
        top_10.to_excel(writer, index=False, sheet_name="top_10_virality")
        df.to_excel(writer, index=False, sheet_name="all_dashboard_data")

        for worksheet in writer.sheets.values():
            worksheet.freeze_panes = "A2"
            for column_cells in worksheet.columns:
                header = column_cells[0].value
                width = 18
                if header == "title":
                    width = 55
                elif header == "thumbnail_url":
                    width = 45
                worksheet.column_dimensions[column_cells[0].column_letter].width = width

    print(f"Excel file created: {OUTPUT_PATH}")
    print(f"Rows exported: {len(df)}")


if __name__ == "__main__":
    main()
