from src.youtube.youtube_client import youtube


def get_comments(
    video_id,
    max_comments=500
):

    comments = []

    next_page_token = None

    while True:

        try:

            response = (
                youtube.commentThreads()
                .list(
                    part="snippet",
                    videoId=video_id,
                    maxResults=100,
                    pageToken=next_page_token
                )
                .execute()
            )

            for item in response["items"]:

                comment = (
                    item["snippet"]
                    ["topLevelComment"]
                    ["snippet"]
                )

                comments.append({

                    "comment_id":
                        item["id"],

                    "video_id":
                        video_id,

                    "author_name":
                        comment.get(
                            "authorDisplayName",
                            ""
                        ),

                    "comment_text":
                        comment.get(
                            "textDisplay",
                            ""
                        ),

                    "like_count":
                        int(
                            comment.get(
                                "likeCount",
                                0
                            )
                        ),

                    "published_at":
                        comment.get(
                            "publishedAt",
                            None
                        )
                })

                if len(comments) >= max_comments:
                    return comments

            next_page_token = response.get(
                "nextPageToken"
            )

            if not next_page_token:
                break

        except Exception as e:

            print(
                f"Comment Extraction Error: {e}"
            )

            break

    return comments