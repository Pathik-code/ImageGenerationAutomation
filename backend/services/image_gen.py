import os
import requests
from abc import ABC, abstractmethod
from openai import OpenAI
import google.generativeai as genai

class ImageGeneratorAdapter(ABC):
    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass

class OpenAIImageAdapter(ImageGeneratorAdapter):
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=api_key) if api_key else None

    def generate(self, prompt: str) -> str:
        if not self.client:
            raise ValueError("OpenAI API Key not set")
        
        response = self.client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality="standard",
            n=1,
        )
        return response.data[0].url

class GeminiImageAdapter(ImageGeneratorAdapter):
    def __init__(self):
        api_key = os.getenv("GOOGLE_API_KEY")
        if api_key:
            genai.configure(api_key=api_key)
            # accessing the imagen model (check specific model name availability)
            # Note: Gemini Pro Vision is for input, creating images requires 'imagen-3.0-generate-001' or similar depending on access.
            # For this MVP, we will try standard 'imagen-3.0' if available, or fail gracefully.
            self.model = None # generic placeholder
        else:
            self.model = None

    def generate(self, prompt: str) -> str:
        # Placeholder for Gemini Image Generation API
        # Currently, public API access to generic Imagen via genai python sdk is limited/beta.
        # We will return a placeholder or mock if not fully available to the user.
        return "https://via.placeholder.com/1024x1024.png?text=Gemini+Image+Generation+Not+Yet+Implemented"

class ImageGenerationService:
    def __init__(self):
        self.adapters = {
            "openai": OpenAIImageAdapter(),
            "gemini": GeminiImageAdapter()
        }
    
    def generate_image(self, prompt: str, model: str = "openai") -> str:
        adapter = self.adapters.get(model)
        if not adapter:
            raise ValueError(f"Model {model} not supported")
        
        return adapter.generate(prompt)
