# YTMusic API Server

A Flask server that provides YouTube Music search and streaming capabilities using ytmusicapi.

## 🚀 Features

- **Search songs** from YouTube Music
- **Get song details** and audio streams
- **Trending music** charts
- **No authentication required** for basic features

## 📡 API Endpoints

### 1. Search Songs
```
GET /api/search?q=song_name&limit=20
```

Response:
```json
{
  "status": "success",
  "count": 20,
  "results": [
    {
      "id": "videoId",
      "title": "Song Title",
      "artist": "Artist Name",
      "album": "Album Name",
      "thumbnail": "https://...",
      "duration": "3:45"
    }
  ]
}
```

### 2. Get Song Details
```
GET /api/song/<videoId>
```

### 3. Get Trending Songs
```
GET /api/trending
```

## 🌐 Free Deployment Options

### Option 1: Render.com (Recommended)
1. Go to https://render.com
2. Sign up for free
3. Click "New +" → "Web Service"
4. Connect your GitHub repo or upload files
5. Set:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
6. Deploy!

### Option 2: Railway.app
1. Go to https://railway.app
2. Sign up with GitHub
3. New Project → Deploy from GitHub
4. Railway auto-detects Python and deploys
5. Get your URL!

### Option 3: PythonAnywhere
1. Go to https://www.pythonanywhere.com
2. Sign up for free account
3. Upload files
4. Configure WSGI
5. Run!

## 📱 Use in Android App

Once deployed, you'll get a URL like:
- `https://your-app.onrender.com`
- `https://your-app.up.railway.app`

Update your Android app to use:
```kotlin
private const val YTMUSIC_BASE_URL = "https://your-app.onrender.com/"
```

## 🔧 Local Testing

```bash
pip install -r requirements.txt
python app.py
```

Server runs on http://localhost:5000

## ⚠️ Important Notes

- Free tier has limitations (may sleep after inactivity)
- First request might be slow (cold start)
- For production, consider paid hosting
- YouTube may rate limit excessive requests

## 📄 License

MIT License - Free to use and modify
