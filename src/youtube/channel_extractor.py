from src.youtube.youtube_client import youtube


def get_channel_details(channel_id):

    response = youtube.channels().list(
        part="snippet,statistics,contentDetails",
        id=channel_id
    ).execute()

    if not response["items"]:
        return None

    item = response["items"][0]

    channel_data = {
        "channel_id": item["id"],

        "channel_name":
            item["snippet"]["title"],

        "description":
            item["snippet"]["description"],

        "subscriber_count":
            int(
                item["statistics"].get(
                    "subscriberCount", 0
                )
            ),

        "total_views":
            int(
                item["statistics"].get(
                    "viewCount", 0
                )
            ),

        "total_videos":
            int(
                item["statistics"].get(
                    "videoCount", 0
                )
            )
    }

    uploads_playlist = (
        item["contentDetails"]
        ["relatedPlaylists"]
        ["uploads"]
    )

    return channel_data, uploads_playlist
        