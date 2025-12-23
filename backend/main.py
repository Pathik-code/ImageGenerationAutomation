from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

from backend.services.text_gen import TextGenerationService
from backend.services.prompt_engine import AdvancedPromptEngine
from backend.services.image_gen import ImageGenerationService
from backend.services.storage import StorageService
from backend.services.instagram import InstagramPublishingService

app = FastAPI(title="Image Generation Service")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Services
text_gen_service = TextGenerationService()
prompt_engine = AdvancedPromptEngine()
image_gen_service = ImageGenerationService()
storage_service = StorageService()
instagram_service = InstagramPublishingService()

# Static files
os.makedirs("backend/static/images", exist_ok=True)
app.mount("/images", StaticFiles(directory="backend/static/images"), name="images")

# Models
class TextGenRequest(BaseModel):
    prompt: str
    model: str = "gemini"

class EnhanceRequest(BaseModel):
    description: str

class ImageGenRequest(BaseModel):
    prompt: str
    model: str = "openai"

class PublishRequest(BaseModel):
    image_id: str
    caption: str

# Endpoints

@app.get("/")
def read_root():
    return {"message": "Image Generation API is running"}

@app.post("/generate-text")
def generate_text(req: TextGenRequest):
    result = text_gen_service.generate_description(req.prompt, req.model)
    return {"description": result}

class RefineRequest(BaseModel):
    description: str
    instruction: str = None
    model: str = "gemini"

@app.post("/refine-text")
def refine_text(req: RefineRequest):
    result = text_gen_service.refine_description(req.description, req.instruction, req.model)
    return {"refined_description": result}

class CaptionRequest(BaseModel):
    description: str
    model: str = "gemini"

@app.post("/generate-caption")
def generate_caption(req: CaptionRequest):
    result = text_gen_service.generate_caption(req.description, req.model)
    return {"caption": result}

@app.post("/enhance-prompt")
def enhance_prompt(req: EnhanceRequest):
    result = prompt_engine.enhance_prompt(req.description)
    return {"enhanced_prompt": result}

@app.post("/generate-image")
def generate_image(req: ImageGenRequest):
    try:
        # Generate Image URL
        image_url = image_gen_service.generate_image(req.prompt, req.model)
        
        # Save to local storage
        entry = storage_service.save_image_from_url(image_url, req.prompt, {"model": req.model})
        
        if not entry:
            raise HTTPException(status_code=500, detail="Failed to save image")
            
        return entry
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
def get_history():
    return storage_service.get_history()

@app.post("/publish")
def publish_to_instagram(req: PublishRequest):
    # Retrieve local file path from storage using image_id
    entry = storage_service.get_image(req.image_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Image ID not found")
        
    result = instagram_service.publish_post(entry["local_path"], req.caption)
    
    if result.get("status") == "error":
        raise HTTPException(status_code=400, detail=result.get("message"))
        
    return result


