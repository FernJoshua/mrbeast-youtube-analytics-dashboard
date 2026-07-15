from src.youtube.youtube_client import youtube


def clean_channel_input(text):
    """
    Accepts:
    MrBeast
    @MrBeast
    https://www.youtube.com/@MrBeast
    """

    text = text.strip()

    if text.startswith("https://www.youtube.com/@"):
        return text.split("@")[1]

    if text.startswith("@"):
        return text[1:]

    return text


def get_channel_id(channel_input):

    channel_input = clean_channel_input(
        channel_input
    )

    response = youtube.search().list(
        part="snippet",
        q=channel_input,
        type="channel",
        maxResults=1
    ).execute()

    items = response.get("items", [])

    if not items:
        raise ValueError(
            f"No channel found for '{channel_input}'"
        )

    return items[0]["snippet"]["channelId"]