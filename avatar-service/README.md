# 3D Avatar Lip-Sync Animation Service

A complete Python FastAPI service with a web frontend for generating 3D avatar lip-sync animations from input text. The system converts text to phonemes, maps phonemes to visemes (mouth shapes), and generates smooth animation keyframes that drive a 3D avatar's mouth movements.

## Quick Links

- 🚀 **[Quick Start Guide](QUICKSTART.md)** - Get up and running in 5 minutes
- 🎬 **[Demo & Examples](DEMO.md)** - Try example inputs and see what's possible
- ✅ **[Implementation Checklist](CHECKLIST.md)** - Verify all features are working
- 🎯 **[Features List](FEATURES.md)** - Complete feature breakdown
- 📚 **Full Documentation** - You're reading it!

## How It Works

```
User Input Text → Backend API → Phoneme Extraction → Viseme Mapping → 
Animation Keyframes → Base64 Encoding → Frontend → 3D Avatar Animation
```

1. **User enters text** (e.g., "Hello world")
2. **Backend converts text to phonemes** using g2p-en (HH, AH0, L, OW1, etc.)
3. **Phonemes mapped to visemes** (mouth shapes: A, E, I, O, U, etc.)
4. **Animation keyframes generated** with blend shape values
5. **Data encoded as Base64** and sent to frontend
6. **Three.js renders 3D avatar** with morph targets
7. **Mouth animates** smoothly through keyframes

## Features

- 🎯 **Text-to-Phoneme Conversion**: Converts English text to phonemes using g2p-en
- 👄 **Phoneme-to-Viseme Mapping**: Maps ARPABET phonemes to mouth shapes (visemes)
- 🎬 **Animation Generation**: Creates smooth keyframe animations with blend shapes
- 🎭 **3D Avatar Rendering**: Real-time 3D avatar using Three.js with morph targets
- 🔄 **Playback Controls**: Play, pause, and reset animation controls
- 📱 **Responsive Design**: Works on desktop and mobile devices
- 🎨 **Modern UI**: Beautiful gradient design with smooth animations

## Project Structure

```
avatar-service/
├── backend/
│   ├── main.py                    # FastAPI application
│   ├── phoneme_mapper.py          # Text-to-phoneme conversion
│   ├── animation_generator.py     # Animation keyframe generation
│   ├── setup_nltk.py              # NLTK data downloader
│   └── requirements.txt           # Python dependencies
├── frontend/
│   ├── index.html                 # Main HTML page
│   ├── style.css                  # Styling
│   └── script.js                  # Three.js avatar and API integration
└── README.md                      # This file
```

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser (Chrome, Firefox, Safari, Edge)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd avatar-service/backend
```

2. Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install Python dependencies:
```bash
pip install -r requirements.txt
```

4. Download required NLTK data:
```bash
python setup_nltk.py
```

5. Start the FastAPI server:
```bash
python -m uvicorn main:app --reload
```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd avatar-service/frontend
```

2. Open `index.html` in your web browser:
```bash
# On macOS
open index.html

# On Linux
xdg-open index.html

# On Windows
start index.html
```

Or simply drag and drop `index.html` into your browser.

Alternatively, you can serve it with a simple HTTP server:
```bash
# Python 3
python -m http.server 8080

# Then open http://localhost:8080 in your browser
```

## Usage

1. **Start the backend server** (if not already running):
   ```bash
   cd avatar-service/backend
   python -m uvicorn main:app --reload
   ```

2. **Open the frontend** in your browser:
   - Navigate to `avatar-service/frontend/index.html`

3. **Enter text** in the input box:
   - Example: "Hello world, how are you today?"

4. **Click "Animate Avatar"** to generate and play the animation

5. **Use playback controls**:
   - ▶ **Play**: Start or resume animation
   - ⏸ **Pause**: Pause the current animation
   - ⏹ **Reset**: Stop and reset to neutral state

## API Documentation

### Endpoints

#### `GET /health`
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "service": "avatar-lip-sync"
}
```

#### `POST /animate`
Generate lip-sync animation from text.

**Request Body:**
```json
{
  "text": "Hello world"
}
```

**Response:**
```json
{
  "animation": "eyJkdXJhdGlvbiI6MS4yLCAia2V5ZnJhbWVzIjpbLi4uXX0=",
  "duration": 1.2,
  "format": "base64"
}
```

**Response Fields:**
- `animation`: Base64-encoded JSON animation data
- `duration`: Total animation duration in seconds
- `format`: Data encoding format (always "base64")

**Animation Data Structure** (decoded):
```json
{
  "duration": 1.2,
  "keyframes": [
    {
      "time": 0.0,
      "viseme": "neutral",
      "blendShapes": {
        "mouthOpen": 0.0,
        "mouthWide": 0.0,
        "mouthRound": 0.0
      }
    },
    {
      "time": 0.12,
      "viseme": "A",
      "blendShapes": {
        "mouthOpen": 0.8,
        "mouthWide": 0.5,
        "mouthRound": 0.0
      }
    }
  ],
  "phonemes": [
    {
      "phoneme": "HH",
      "viseme": "K",
      "start_time": 0.0,
      "duration": 0.12
    }
  ]
}
```

### Example Request

Using curl:
```bash
curl -X POST "http://localhost:8000/animate" \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello world"}'
```

Using Python:
```python
import requests

response = requests.post(
    "http://localhost:8000/animate",
    json={"text": "Hello world"}
)
data = response.json()
print(f"Animation duration: {data['duration']}s")
```

Using JavaScript:
```javascript
const response = await fetch('http://localhost:8000/animate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text: 'Hello world' })
});
const data = await response.json();
console.log('Animation duration:', data.duration);
```

## Technical Details

### Phoneme-to-Viseme Mapping

The system maps ARPABET phonemes to the following visemes:

- **A**: AA, AE, AH, AY (open mouth, wide)
- **E**: EH, EY (medium open, wide)
- **I**: IH, IY, Y (narrow open, wide)
- **O**: AO, AW, OW, OY (open, round)
- **U**: UH, UW, W (narrow open, round)
- **M**: M, P, B (lips closed)
- **F**: F, V (teeth on lower lip)
- **S**: S, Z (teeth close, slight smile)
- **SH**: SH, ZH, CH, JH (lips forward, round)
- **T**: T, D, N, L (tongue to teeth/palate)
- **G**: G, K, NG, HH (back of tongue)
- **R**: R, ER (lips slightly forward)
- **TH**: TH, DH (tongue between teeth)

### Blend Shapes

Each viseme maps to three blend shape values:

- **mouthOpen**: 0.0 to 1.0 (vertical mouth opening)
- **mouthWide**: 0.0 to 1.0 (horizontal mouth width)
- **mouthRound**: 0.0 to 1.0 (lip rounding/protrusion)

### Animation Timing

- Average phoneme duration: **0.12 seconds**
- Transition duration: **0.05 seconds**
- Smooth interpolation between keyframes
- Automatic return to neutral state at end

## Browser Compatibility

- ✅ Chrome 90+
- ✅ Firefox 88+
- ✅ Safari 14+
- ✅ Edge 90+

Requires WebGL support for 3D rendering.

## Troubleshooting

### Backend Issues

**Issue**: `ModuleNotFoundError: No module named 'g2p_en'`
- **Solution**: Install dependencies: `pip install -r requirements.txt`

**Issue**: `Address already in use`
- **Solution**: Change port: `uvicorn main:app --port 8001`

### Frontend Issues

**Issue**: CORS errors in browser console
- **Solution**: Ensure backend is running with CORS enabled (configured in `main.py`)

**Issue**: Animation not playing
- **Solution**: Check that backend is running on `http://localhost:8000`
- Update `API_URL` in `script.js` if using different port

**Issue**: Three.js not loading
- **Solution**: Check internet connection (CDN required)
- Or download Three.js locally and update the script tag in `index.html`

## Future Enhancements

- 🎤 Audio input for speech-to-text
- 🎨 Customizable avatar appearance
- 📊 Real-time waveform visualization
- 💾 Export animations as video or data files
- 🌍 Multi-language support
- 🎭 Multiple avatar models
- 🔊 Audio playback synchronized with animation

## License

MIT License - Feel free to use and modify for your projects.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Credits

- **FastAPI**: Modern Python web framework
- **Three.js**: JavaScript 3D library
- **g2p-en**: Grapheme-to-phoneme conversion library
