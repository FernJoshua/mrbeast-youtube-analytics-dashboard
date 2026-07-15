from src.youtube.youtube_client import youtube


def get_video_ids(playlist_id):

    video_ids = []

    next_page_token = None

    while True:

        response = youtube.playlistItems().list(
            part="contentDetails",
            playlistId=playlist_id,
            maxResults=50,
            pageToken=next_page_token
        ).execute()

        for item in response["items"]:

            video_ids.append(
                item["contentDetails"]["videoId"]
            )

        next_page_token = response.get(
            "nextPageToken"
        )

        if not next_page_token:
            break

    return video_ids


def get_video_details(video_ids):

    videos = []

    for i in range(0, len(video_ids), 50):

        batch = video_ids[i:i+50]

        response = youtube.videos().list(
            part="snippet,statistics,contentDetails",
            id=",".join(batch)
        ).execute()

        for item in response["items"]:

            videos.append({

                "video_id":
                    item["id"],

                "channel_id":
                    item["snippet"]["channelId"],

                "title":
                    item["snippet"]["title"],

                "description":
                    item["snippet"]["description"],

                "published_at":
                    item["snippet"]["publishedAt"],

                "duration":
                    item["contentDetails"]["duration"],

                "view_count":
                    int(
                        item["statistics"].get(
                            "viewCount", 0
                        )
                    ),

                "like_count":
                    int(
                        item["statistics"].get(
                            "likeCount", 0
                        )
                    ),

                "comment_count":
                    int(
                        item["statistics"].get(
                            "commentCount", 0
                        )
                    ),

                "category_id":
                    item["snippet"].get(
                        "categoryId", ""
                    ),

                "tags":
                    ",".join(
                        item["snippet"].get(
                            "tags", []
                        )
                    ),

                "thumbnail_url":
                    item["snippet"]["thumbnails"]
                    ["high"]["url"]
            })

    return videos