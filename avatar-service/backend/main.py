from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import json
import base64
from phoneme_mapper import PhonemeMapper
from animation_generator import AnimationGenerator

app = FastAPI(title="Avatar Lip-Sync Animation Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

phoneme_mapper = PhonemeMapper()
animation_generator = AnimationGenerator()

class AnimationRequest(BaseModel):
    text: str

class AnimationResponse(BaseModel):
    animation: str
    duration: float
    format: str

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "avatar-lip-sync"}

@app.post("/animate", response_model=AnimationResponse)
async def create_animation(request: AnimationRequest):
    if not request.text or not request.text.strip():
        raise HTTPException(status_code=400, detail="Text input cannot be empty")
    
    try:
        phoneme_data = phoneme_mapper.text_to_phonemes(request.text)
        
        if not phoneme_data:
            raise HTTPException(status_code=400, detail="Could not extract phonemes from text")
        
        animation_data = animation_generator.generate_animation(phoneme_data)
        
        animation_json = json.dumps(animation_data)
        animation_base64 = base64.b64encode(animation_json.encode('utf-8')).decode('utf-8')
        
        return AnimationResponse(
            animation=animation_base64,
            duration=animation_data['duration'],
            format="base64"
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Animation generation failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
