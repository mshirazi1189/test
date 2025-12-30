# Avatar Lip-Sync Animation - Demo & Examples

## Live Demo Instructions

### Method 1: Quick Demo (Recommended)

**Terminal 1 - Backend:**
```bash
cd avatar-service/backend
source venv/bin/activate
python -m uvicorn main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd avatar-service/frontend
python3 serve.py
```

Then open **http://localhost:8080** in your browser.

### Method 2: Direct File Access

1. Start the backend (Terminal 1)
2. Open `frontend/index.html` directly in your browser

## Example Text Inputs

Try these examples to see different mouth movements:

### Short Phrases
- "Hello world"
- "How are you?"
- "Good morning"
- "Nice to meet you"

### Vowel-Heavy
- "Oh no, you know"
- "I see the sea"
- "A bee ate an apple"

### Consonant Clusters
- "The quick brown fox"
- "Peter Piper picked peppers"
- "She sells seashells"

### Long Sentences
- "The quick brown fox jumps over the lazy dog"
- "Welcome to the avatar lip-sync animation demonstration"
- "Technology enables us to create amazing visual experiences"

## API Examples

### cURL Example
```bash
curl -X POST http://localhost:8000/animate \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello world"}' | jq
```

### Python Example
```python
import requests
import json
import base64

response = requests.post(
    "http://localhost:8000/animate",
    json={"text": "Hello world"}
)

data = response.json()
print(f"Duration: {data['duration']}s")

# Decode animation
animation = json.loads(base64.b64decode(data['animation']))
print(f"Keyframes: {len(animation['keyframes'])}")
print(f"Phonemes: {len(animation['phonemes'])}")
```

### JavaScript Example
```javascript
const response = await fetch('http://localhost:8000/animate', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({ text: 'Hello world' })
});

const data = await response.json();
console.log('Duration:', data.duration);

// Decode Base64 animation
const animationJson = atob(data.animation);
const animation = JSON.parse(animationJson);
console.log('Keyframes:', animation.keyframes.length);
```

## What to Look For

### Mouth Shapes (Visemes)

Watch how the avatar's mouth changes shape for different sounds:

- **A** (ah): Wide open mouth - try "car", "father"
- **E** (eh): Medium open, wide - try "bed", "met"
- **I** (ee): Narrow open, wide smile - try "see", "meet"
- **O** (oh): Round, open mouth - try "go", "home"
- **U** (oo): Round, pursed lips - try "you", "blue"
- **M/P/B**: Lips closed - try "mom", "pop", "baby"
- **F/V**: Teeth on lower lip - try "fish", "very"
- **S/Z**: Slight smile, teeth close - try "snake", "zebra"

### Animation Quality

- **Smooth Transitions**: Watch how the mouth smoothly moves between shapes
- **Timing**: Notice the ~0.12s duration per phoneme
- **Neutral State**: Avatar returns to neutral (closed mouth) at the end
- **Blend Shapes**: Three morph targets work together (open, wide, round)

## Technical Demo

### View Animation Data

1. Enter text and click "Animate Avatar"
2. Open browser Developer Tools (F12)
3. Go to Network tab
4. Look for the `/animate` POST request
5. View the response to see the Base64-encoded animation data

### Decode Animation in Console

```javascript
// After animating, run this in the browser console:
const lastResponse = await fetch('http://localhost:8000/animate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ text: 'test' })
});
const data = await lastResponse.json();
const animation = JSON.parse(atob(data.animation));
console.table(animation.phonemes);
console.table(animation.keyframes);
```

## Performance Notes

- **Animation Generation**: Typically <100ms for short phrases
- **Frontend Rendering**: 60 FPS with Three.js
- **Network Latency**: Depends on your connection
- **Browser Compatibility**: Requires WebGL support

## Customization Ideas

### Backend
- Adjust phoneme duration in `phoneme_mapper.py`
- Modify blend shape values in `animation_generator.py`
- Add more viseme mappings
- Change transition timing

### Frontend
- Modify avatar appearance (color, size, shape)
- Add background/environment
- Change lighting
- Add audio playback
- Export animation as video

## Troubleshooting

### Animation is too fast/slow
- Modify `average_phoneme_duration` in `backend/phoneme_mapper.py`
- Default is 0.12 seconds per phoneme

### Mouth movements too subtle
- Increase blend shape values in `backend/animation_generator.py`
- Default ranges from 0.0 to 1.0

### Avatar not visible
- Check browser console for WebGL errors
- Make sure Three.js CDN is accessible
- Try a different browser

## Next Steps

- Add audio synthesis with timing synchronization
- Train ML model for more accurate phoneme timing
- Add facial expressions (eyebrows, eyes)
- Support multiple languages
- Add real-time speech-to-animation
