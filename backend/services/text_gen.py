import os
import google.generativeai as genai
from openai import OpenAI
from backend.prompts import (
    TEXT_GEN_SYSTEM_PROMPT, 
    TEXT_GEN_AUTO_PROMPT, 
    CAPTION_GEN_PROMPT,
    PROMPT_REFINE_INSTRUCTION,
    PROMPT_REFINE_AUTO
)

class TextGenerationService:
    def __init__(self):
        self._setup_openai()
        self._setup_gemini()
        
    def _setup_openai(self):
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            self.openai_client = OpenAI(api_key=api_key)
        else:
            self.openai_client = None
            print("Warning: OPENAI_API_KEY not found.")

    def _setup_gemini(self):
        api_key = os.getenv("GOOGLE_API_KEY")
        if api_key:
            genai.configure(api_key=api_key)
            # Switched to gemini-1.5-flash for better availability and speed
            self.gemini_model = genai.GenerativeModel('gemini-1.5-flash')
        else:
            self.gemini_model = None
            print("Warning: GOOGLE_API_KEY not found.")

    def generate_description(self, prompt: str, model_type: str = "gemini") -> str:
        """
        Converts a raw idea into a structured description.
        """
        system_instruction = TEXT_GEN_SYSTEM_PROMPT

        if prompt.lower() == "auto":
            prompt = TEXT_GEN_AUTO_PROMPT

        try:
            if model_type == "openai" and self.openai_client:
                response = self.openai_client.chat.completions.create(
                    model="gpt-4o",
                    messages=[
                        {"role": "system", "content": system_instruction},
                        {"role": "user", "content": prompt}
                    ]
                )
                return response.choices[0].message.content.strip()
            
            elif model_type == "gemini" and self.gemini_model:
                full_prompt = f"{system_instruction}\n\nUser Idea: {prompt}\n\nDescription:"
                response = self.gemini_model.generate_content(full_prompt)
                return response.text.strip()
            
            else:
                return f"Error: {model_type} client not initialized or invalid model type."

        except Exception as e:
            return f"Error generating text: {str(e)}"

    def refine_description(self, base_description: str, instruction: str = None, model_type: str = "gemini") -> str:
        """
        Refines an existing description based on user instruction or auto-enhancement.
        """
        if instruction:
            prompt = PROMPT_REFINE_INSTRUCTION.format(description=base_description, instruction=instruction)
        else:
            prompt = PROMPT_REFINE_AUTO.format(description=base_description)

        try:
            if model_type == "openai" and self.openai_client:
                response = self.openai_client.chat.completions.create(
                    model="gpt-4o",
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.choices[0].message.content.strip()
            
            elif model_type == "gemini" and self.gemini_model:
                response = self.gemini_model.generate_content(prompt)
                return response.text.strip()
            
            else:
                return "Could not refine text: Model not available."
        except Exception as e:
            return f"Error refining text: {str(e)}"

    def generate_caption(self, description: str, model_type: str = "gemini") -> str:
        """
        Generates an Instagram caption with hashtags based on the image description.
        """
        prompt = CAPTION_GEN_PROMPT.format(description=description)
        
        try:
            if model_type == "openai" and self.openai_client:
                response = self.openai_client.chat.completions.create(
                    model="gpt-4o",
                    messages=[{"role": "user", "content": prompt}]
                )
                return response.choices[0].message.content.strip()
            
            elif model_type == "gemini" and self.gemini_model:
                response = self.gemini_model.generate_content(prompt)
                return response.text.strip()
            
            else:
                return "Could not generate caption: Model not available."
        except Exception as e:
            return f"Error generating caption: {str(e)}"
