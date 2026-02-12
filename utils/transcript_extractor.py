from youtube_transcript_api import NoTranscriptFound, YouTubeTranscriptApi,TranscriptsDisabled
import re

def extract_transcript(video_url):
    """Extracts video ID from different YouTube URL formats."""
    # We use Regex to hunt for the 11-character ID after 'v=' or 'youtu.be/'
    match = re.search(r"(?:v=|\/)([0-9A-Za-z_-]{11}).*", video_url)
    return match.group(1) if match else None

def get_transcript(video_id):
    """Fetches the transcript for a given YouTube video URL."""
    try:
        api = YouTubeTranscriptApi()
        #The .fetch() method grabs the suitable object list
        transcript = api.fetch(video_id)
        # we join the list into single long string of text
        return " ".join([t.text for t in transcript])
    
    except TranscriptsDisabled:
        return "Error: Transcripts are disabled for this video."
    except NoTranscriptFound:
        return "Error: No transcript found for this video."
    except Exception as e:
        return f"Error: {str(e)}"