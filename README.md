# YouTube Playlist Summarizer

This is a simple web application that takes a YouTube playlist URL as input and generates summaries for each video in the playlist. You can also export the summaries as a text file.

## Features

- Summarize all videos in a YouTube playlist.
- Provides summaries in two formats: paragraph and bullet points.
- Export summaries to a `.txt` file.
- No YouTube API key required.

## How to Run

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd yt-pl-parser-jules
    ```

2.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Flask application:**
    ```bash
    python app.py
    ```

4.  **Open your browser and navigate to:**
    ```
    http://127.0.0.1:5001
    ```

## How to Use

1.  Paste a YouTube playlist URL into the input field.
2.  Click the "Summarize" button.
3.  The summaries for each video will be displayed on the page.
4.  Click the "Export Summaries" button to download a text file with all the summaries.

## How it Works

- The application uses `requests` and `BeautifulSoup` to scrape the YouTube playlist page and extract the video IDs. This avoids the need for a YouTube API key.
- The `youtube-transcript-api` library is used to fetch the transcript for each video.
- The `sumy` library is used to generate the summaries from the transcripts.
- The backend is a Flask web server that serves the frontend and provides a REST API for summarization and exporting.
- The frontend is built with simple HTML, CSS, and JavaScript.