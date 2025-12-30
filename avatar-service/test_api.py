#!/usr/bin/env python3
"""
Test script for the Avatar Lip-Sync Animation API
"""
import requests
import json
import base64

API_URL = "http://localhost:8000"

def test_health():
    """Test the health endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f"{API_URL}/health")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_animate(text):
    """Test the animate endpoint"""
    print(f"Testing /animate endpoint with text: '{text}'")
    response = requests.post(
        f"{API_URL}/animate",
        json={"text": text}
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"Status Code: {response.status_code}")
        print(f"Duration: {data['duration']}s")
        print(f"Format: {data['format']}")
        
        decoded_animation = json.loads(base64.b64decode(data['animation']))
        print(f"Keyframes: {len(decoded_animation['keyframes'])}")
        print(f"Phonemes: {len(decoded_animation['phonemes'])}")
        
        print("\nPhoneme breakdown:")
        for phoneme in decoded_animation['phonemes']:
            print(f"  - {phoneme['phoneme']:<6} -> {phoneme['viseme']:<4} @ {phoneme['start_time']:.2f}s")
        
        print("\nFirst 5 keyframes:")
        for i, kf in enumerate(decoded_animation['keyframes'][:5]):
            bs = kf['blendShapes']
            print(f"  {i+1}. t={kf['time']:.2f}s, viseme={kf['viseme']:<8}, "
                  f"open={bs['mouthOpen']:.1f}, wide={bs['mouthWide']:.1f}, round={bs['mouthRound']:.1f}")
    else:
        print(f"Error: {response.status_code}")
        print(response.json())
    print()

def test_empty_text():
    """Test with empty text"""
    print("Testing /animate endpoint with empty text...")
    response = requests.post(
        f"{API_URL}/animate",
        json={"text": ""}
    )
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

if __name__ == "__main__":
    print("=" * 80)
    print("Avatar Lip-Sync Animation API Test")
    print("=" * 80)
    print()
    
    try:
        test_health()
        test_animate("Hello world")
        test_animate("How are you today?")
        test_animate("The quick brown fox jumps over the lazy dog")
        test_empty_text()
        
        print("=" * 80)
        print("All tests completed!")
        print("=" * 80)
    except requests.exceptions.ConnectionError:
        print("ERROR: Could not connect to the API server.")
        print("Please make sure the backend server is running:")
        print("  cd avatar-service/backend")
        print("  source venv/bin/activate")
        print("  python -m uvicorn main:app --reload")
