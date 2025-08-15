from youtube_transcript_api import YouTubeTranscriptApi
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer as Summarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words
import requests
from bs4 import BeautifulSoup
import re
import nltk

LANGUAGE = "english"
SENTENCES_COUNT_PARA = 5
SENTENCES_COUNT_BULLET = 5

def get_playlist_video_ids(playlist_url):
    """
    Scrapes a YouTube playlist page to get all video IDs.
    This is a workaround to avoid needing a YouTube API key.
    """
    try:
        response = requests.get(playlist_url)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching playlist: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')

    # This regex is specific to the current YouTube page structure and might break if they change it.
    video_ids = re.findall(r'"watchEndpoint":{"videoId":"([^"]+)"', response.text)

    # Remove duplicates
    return list(dict.fromkeys(video_ids))

def generate_summaries(video_ids):
    """
    Generates summaries for a list of video IDs.
    """
    # Make sure the punkt tokenizer is available
    try:
        nltk.data.find('tokenizers/punkt')
        nltk.data.find('tokenizers/punkt_tab')
    except LookupError:
        nltk.download('punkt')
        nltk.download('punkt_tab')

    ytt_api = YouTubeTranscriptApi()
    summaries = []
    for video_id in video_ids:
        try:
            transcript_list = ytt_api.list(video_id)
            transcript = transcript_list.find_transcript(['en']).fetch()
            transcript_text = ' '.join([d.text for d in transcript])

            parser = PlaintextParser.from_string(transcript_text, Tokenizer(LANGUAGE))
            stemmer = Stemmer(LANGUAGE)
            summarizer = Summarizer(stemmer)
            summarizer.stop_words = get_stop_words(LANGUAGE)

            # Paragraph summary
            summary_para_sentences = summarizer(parser.document, SENTENCES_COUNT_PARA)
            summary_para = ' '.join([str(sentence) for sentence in summary_para_sentences])

            # Bullet point summary
            summary_bullet_sentences = summarizer(parser.document, SENTENCES_COUNT_BULLET)
            summary_bullet = [str(sentence) for sentence in summary_bullet_sentences]

            # A more robust solution would be to use the YouTube API to get the video title
            video_title = f"Video ID: {video_id}"

            summaries.append({
                'title': video_title,
                'paragraph_summary': summary_para,
                'bullet_summary': summary_bullet
            })

        except Exception as e:
            print(f"Could not process video {video_id}: {e}")
            # Optionally, add an error message for this video to the response
            summaries.append({
                'title': f"Video ID: {video_id}",
                'error': f"Could not retrieve or process transcript for video {video_id}."
            })

    return summaries
