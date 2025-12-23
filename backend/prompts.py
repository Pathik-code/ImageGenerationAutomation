"""
Configuration file for prompts and text generation modifiers.
"""

# Text Generation Service Prompts
TEXT_GEN_SYSTEM_PROMPT = (
    "You are a creative assistant for an AI Art Generator. "
    "Your goal is to take a short user idea and expand it into a "
    "vivid, descriptive paragraph suitable for an image generator. "
    "Focus on visual details, mood, and composition. "
    "Keep it under 100 words. "
    "IMPORTANT: Ensure the description is strictly Safe for Work (SFW) and PG-rated. "
    "Avoid any violence, gore, nudity, sexual content, or sensitive controversial topics."
)

TEXT_GEN_AUTO_PROMPT = "A random, creative, visually stunning, and strict PG-rated concept for an image. Avoid any NSFW or violent themes."

# Instagram Caption Prompt
CAPTION_GEN_PROMPT = (
    "You are a social media manager. Create an engaging Instagram caption "
    "for an AI-generated image described as: '{description}'. "
    "Include relevant hashtags. "
    "Keep the caption exciting but professional. "
    "Output format: Just the caption text and hashtags. Do NOt include 'Caption:' or any other labels."
)

# Refinement Prompts
PROMPT_REFINE_INSTRUCTION = (
    "You are an AI art director. Refine the following image description based on the user's instruction.\n"
    "Original Description: {description}\n"
    "User Instruction: {instruction}\n"
    "Goal: Incorporate the changes naturally while keeping the description vivid and under 100 words. "
    "Ensure the result is strict PG-rated."
)

PROMPT_REFINE_AUTO = (
    "You are an AI art director. Enhance the following image description to be more authentic, detailed, and visually rich.\n"
    "Original Description: {description}\n"
    "Goal: Add specific textures, lighting details, and atmospheric elements to make it look like a high-end photograph or masterpiece art. "
    "Keep it under 100 words and strict PG-rated."
)

# Prompt Engine Modifiers
PROMPT_MODIFIERS = {
    "lighting": [
        "soft studio lighting", 
        "cinematic lighting", 
        "natural sunlight", 
        "neon lights", 
        "dramatic shadows", 
        "golden hour"
    ],
    "camera": [
        "85mm lens", 
        "wide angle", 
        "macro", 
        "f/1.8 aperture", 
        "4k detail", 
        "drone shot"
    ],
    "style": [
        "modern aesthetic", 
        "hyperrealistic", 
        "digital art", 
        "oil painting", 
        "minimalist", 
        "cyberpunk", 
        "vaporwave"
    ],
    "quality": [
        "high resolution", 
        "8k", 
        "highly detailed", 
        "sharp focus", 
        "masterpiece"
    ]
}
