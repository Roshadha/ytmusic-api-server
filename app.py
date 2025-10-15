from flask import Flask, jsonify, request
from flask_cors import CORS
from ytmusicapi import YTMusic
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for Android app

# Initialize YTMusic without authentication (public access)
yt = YTMusic()

@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "message": "YTMusic API Server is running",
        "endpoints": {
            "search": "/api/search?q=song_name",
            "song": "/api/song/<videoId>",
            "trending": "/api/trending"
        }
    })

@app.route('/api/search')
def search():
    """Search for songs on YouTube Music"""
    query = request.args.get('q', '')
    limit = request.args.get('limit', 20, type=int)
    
    if not query:
        return jsonify({"error": "Query parameter 'q' is required"}), 400
    
    try:
        results = yt.search(query, filter="songs", limit=limit)
        
        # Format results for Android app
        songs = []
        for item in results:
            if item.get('videoId'):
                song = {
                    "id": item['videoId'],
                    "title": item.get('title', 'Unknown'),
                    "artist": item['artists'][0]['name'] if item.get('artists') else 'Unknown Artist',
                    "album": item.get('album', {}).get('name', 'Single') if item.get('album') else 'Single',
                    "thumbnail": item['thumbnails'][-1]['url'] if item.get('thumbnails') else '',
                    "duration": item.get('duration', '0:00')
                }
                songs.append(song)
        
        return jsonify({
            "status": "success",
            "count": len(songs),
            "results": songs
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/song/<video_id>')
def get_song(video_id):
    """Get song details and audio URL"""
    try:
        song_info = yt.get_song(video_id)
        
        # Get streaming data
        streaming_data = song_info.get('streamingData', {})
        formats = streaming_data.get('adaptiveFormats', [])
        
        # Find audio-only format
        audio_url = None
        for fmt in formats:
            if 'audio' in fmt.get('mimeType', '').lower():
                audio_url = fmt.get('url')
                break
        
        return jsonify({
            "status": "success",
            "videoId": video_id,
            "audioUrl": audio_url,
            "details": song_info.get('videoDetails', {})
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/trending')
def trending():
    """Get trending songs"""
    try:
        charts = yt.get_charts()
        songs = []
        
        if charts and 'items' in charts:
            for item in charts['items'][:20]:
                if item.get('videoId'):
                    song = {
                        "id": item['videoId'],
                        "title": item.get('title', 'Unknown'),
                        "artist": item['artists'][0]['name'] if item.get('artists') else 'Unknown',
                        "thumbnail": item['thumbnails'][-1]['url'] if item.get('thumbnails') else ''
                    }
                    songs.append(song)
        
        return jsonify({
            "status": "success",
            "count": len(songs),
            "results": songs
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
