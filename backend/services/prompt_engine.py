import random
from backend.prompts import PROMPT_MODIFIERS

class AdvancedPromptEngine:
    def __init__(self):
        self.modifiers = PROMPT_MODIFIERS

    def enhance_prompt(self, base_description: str) -> str:
        """
        Enhances the base description with style, lighting, and camera details.
        """
        # Basic randomization for MVP to ensure variety
        # In a more advanced version, we could use an LLM here too, 
        # or have logic based on keywords in the description.
        
        lighting = random.choice(self.modifiers["lighting"])
        camera = random.choice(self.modifiers["camera"])
        style = random.choice(self.modifiers["style"])
        quality = ", ".join(random.sample(self.modifiers["quality"], 2))
        
        # Construct the final prompt
        final_prompt = (
            f"{base_description}, "
            f"{style}, {lighting}, {camera}, {quality}"
        )
        
        return final_prompt
