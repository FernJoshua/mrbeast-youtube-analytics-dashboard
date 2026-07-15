import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
INPUT_PATH = PROJECT_ROOT / "data" / "tableau_video_performance.csv"
OUTPUT_PATH = PROJECT_ROOT / "data" / "tableau_video_performance_clean.csv"

TEXT_COLUMNS = [
    "video_id",
    "channel_name",
    "title",
    "published_at",
    "duration",
    "category_id",
    "thumbnail_url",
]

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

OUTPUT_COLUMNS = TEXT_COLUMNS + NUMERIC_COLUMNS


def repair_mojibake(value):
    if value is None:
        return ""

    text = str(value)

    # Keep each record on one line for Tableau Public CSV import stability.
    text = " ".join(text.replace("\r", " ").replace("\n", " ").split())

    # Try to repair common UTF-8 text that was decoded through a Windows code page.
    for encoding in ("cp1252", "latin1"):
        try:
            repaired = text.encode(encoding).decode("utf-8")
        except UnicodeError:
            continue

        if repaired.count("�") <= text.count("�"):
            text = repaired
            break

    return text


def clean_number(value):
    if value is None or value == "":
        return "0"
    return value


def main():
    if not INPUT_PATH.exists():
        raise FileNotFoundError(
            f"Missing source CSV: {INPUT_PATH}. Export tableau_video_performance.csv first."
        )

    with INPUT_PATH.open("r", encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        rows = []

        for row in reader:
            clean_row = {}

            for column in TEXT_COLUMNS:
                clean_row[column] = repair_mojibake(row.get(column, ""))

            for column in NUMERIC_COLUMNS:
                clean_row[column] = clean_number(row.get(column, ""))

            rows.append(clean_row)

    with OUTPUT_PATH.open("w", encoding="utf-8-sig", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Clean Tableau CSV created: {OUTPUT_PATH}")
    print(f"Rows exported: {len(rows)}")


if __name__ == "__main__":
    main()
