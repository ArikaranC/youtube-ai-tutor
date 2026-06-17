from youtube_transcript_api import YouTubeTranscriptApi

video_id = "JUvRim50Kp4"

try:
    transcript = YouTubeTranscriptApi.get_transcript(video_id)
    print("Success")
    print(transcript[:3])
except Exception as e:
    print(e)