# Quick Start Guide

Get the Avatar Lip-Sync Animation Service running in 5 minutes!

## Step 1: Start the Backend

```bash
cd avatar-service/backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python setup_nltk.py
python -m uvicorn main:app --reload
```

The backend will start on `http://localhost:8000`

## Step 2: Open the Frontend

In a new terminal window:

```bash
cd avatar-service/frontend
```

Then open `index.html` in your web browser:

- **macOS**: `open index.html`
- **Linux**: `xdg-open index.html`
- **Windows**: `start index.html`

Or start a simple HTTP server:

```bash
# Python 3
python3 -m http.server 8080
# Then open http://localhost:8080 in your browser
```

## Step 3: Try It Out!

1. Enter some text in the input box (e.g., "Hello world, how are you today?")
2. Click "Animate Avatar"
3. Watch the 3D avatar's mouth move as it speaks!
4. Use the Play/Pause/Reset controls to control playback

## Test the API

You can also test the API directly:

```bash
cd avatar-service
python3 backend/venv/bin/python test_api.py
```

Or use curl:

```bash
curl -X POST http://localhost:8000/animate \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello world"}'
```

## Troubleshooting

### Backend won't start
- Make sure you activated the virtual environment
- Make sure you ran `python setup_nltk.py` to download NLTK data
- Check if port 8000 is already in use

### Frontend shows CORS errors
- Make sure the backend is running on `http://localhost:8000`
- Check the browser console for error messages

### Animation doesn't play
- Check that the backend returned a valid response
- Open the browser's developer console to see error messages
- Make sure you entered non-empty text

## Next Steps

- See `README.md` for full documentation
- Check `test_api.py` for API usage examples
- Experiment with different text inputs to see various mouth movements
