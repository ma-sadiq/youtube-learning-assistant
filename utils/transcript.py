from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi


def extract_video_id(url):
    """
    Extract video ID from different YouTube URL formats.
    """

    parsed_url = urlparse(url)

    # https://youtu.be/<id>
    if parsed_url.hostname == "youtu.be":
        return parsed_url.path.lstrip("/")

    # https://youtube.com/watch?v=<id>
    if parsed_url.path == "/watch":
        return parse_qs(parsed_url.query).get("v", [None])[0]

    # https://youtube.com/shorts/<id>
    if parsed_url.path.startswith("/shorts/"):
        return parsed_url.path.split("/")[2]

    # https://youtube.com/embed/<id>
    if parsed_url.path.startswith("/embed/"):
        return parsed_url.path.split("/")[2]

    return None


def transcript_to_text(transcript):
    """
    Convert transcript snippets into one string.
    """

    return " ".join(item.text for item in transcript)


def select_best_transcript(transcript_list):
    """
    Select the best transcript.

    Preference:
    1. English
    2. First available transcript
    """

    available = list(transcript_list)

    print("\n========== AVAILABLE TRANSCRIPTS ==========")

    for t in available:
        print(
            f"{t.language} | "
            f"{t.language_code} | "
            f"Generated={t.is_generated} | "
            f"Translatable={t.is_translatable}"
        )

    print("===========================================\n")

    # Prefer English if available
    for transcript in available:
        if transcript.language_code == "en":
            return transcript, False

    # Otherwise use the first available transcript
    return available[0], False


def get_transcript(url):
    """
    Fetch transcript and return metadata.
    """

    video_id = extract_video_id(url)

    if not video_id:
        raise ValueError("Invalid YouTube URL.")

    api = YouTubeTranscriptApi()

    transcript_list = api.list(video_id)

    transcript, translated = select_best_transcript(transcript_list)

    fetched = transcript.fetch()

    return {
        "text": transcript_to_text(fetched),
        "language": transcript.language,
        "language_code": transcript.language_code,
        "translated": translated,
    }