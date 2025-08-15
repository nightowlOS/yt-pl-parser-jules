from flask import Flask, render_template, request, jsonify, make_response
from core import get_playlist_video_ids, generate_summaries
import nltk

# Download the 'punkt' tokenizer
# This will be handled by the user running the setup instructions.
# In a production app, this would be part of the deployment process.
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    # This will still hang if run in a non-interactive environment.
    # The user has been advised to run this manually.
    nltk.download('punkt')


app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.get_json()
    playlist_url = data.get('playlist_url')

    if not playlist_url:
        return jsonify({'error': 'Playlist URL is required.'}), 400

    video_ids = get_playlist_video_ids(playlist_url)
    if not video_ids:
        return jsonify({'error': 'Could not extract video IDs from the playlist URL. The playlist might be private or the URL is incorrect.'}), 400

    summaries = generate_summaries(video_ids)
    return jsonify({'summaries': summaries})


@app.route('/export', methods=['POST'])
def export_summaries():
    data = request.get_json()
    summaries = data.get('summaries')

    if not summaries:
        return jsonify({'error': 'No summaries to export.'}), 400

    # Format the summaries into a single text string
    export_data = ""
    for summary in summaries:
        export_data += f"Title: {summary['title']}\n"
        if 'error' in summary:
            export_data += f"Error: {summary['error']}\n"
        else:
            export_data += "Paragraph Summary:\n"
            export_data += f"{summary['paragraph_summary']}\n\n"
            export_data += "Bullet Points:\n"
            for point in summary['bullet_summary']:
                export_data += f"- {point}\n"
        export_data += "\n" + "="*50 + "\n\n"

    response = make_response(export_data)
    response.headers['Content-Disposition'] = 'attachment; filename=summaries.txt'
    response.mimetype = 'text/plain'
    return response

if __name__ == '__main__':
    app.run(debug=True, port=5001)
