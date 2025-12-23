import os
import requests
import json
import uuid
from datetime import datetime

class StorageService:
    def __init__(self, base_dir: str = "backend/static/images", data_dir: str = "backend/data"):
        self.base_dir = base_dir
        self.data_dir = data_dir
        self.history_file = os.path.join(data_dir, "history.json")
        
        os.makedirs(base_dir, exist_ok=True)
        os.makedirs(data_dir, exist_ok=True)
        
        if not os.path.exists(self.history_file):
            with open(self.history_file, 'w') as f:
                json.dump([], f)

    def save_image_from_url(self, image_url: str, prompt: str, metadata: dict = None) -> dict:
        """
        Downloads image from URL, saves to disk, and updates history.
        """
        try:
            # Generate unique filename
            img_id = str(uuid.uuid4())
            filename = f"{img_id}.png"
            filepath = os.path.join(self.base_dir, filename)
            
            # Download image
            response = requests.get(image_url)
            if response.status_code == 200:
                with open(filepath, 'wb') as f:
                    f.write(response.content)
            else:
                raise Exception(f"Failed to download image from {image_url}")
            
            # Record entry
            entry = {
                "id": img_id,
                "filename": filename,
                "prompt": prompt,
                "metadata": metadata or {},
                "timestamp": datetime.now().isoformat(),
                "local_url": f"/images/{filename}"
            }
            
            self._append_history(entry)
            return entry
            
        except Exception as e:
            print(f"Error saving image: {str(e)}")
            return None

    def _append_history(self, entry: dict):
        try:
            with open(self.history_file, 'r+') as f:
                data = json.load(f)
                data.append(entry)
                f.seek(0)
                json.dump(data, f, indent=4)
        except Exception as e:
            print(f"Error updating history: {str(e)}")

    def get_history(self):
        try:
            with open(self.history_file, 'r') as f:
                return json.load(f)
        except:
            return []

    def get_image(self, image_id: str) -> dict:
        """
        Retrieves image entry by ID and adds absolute local path.
        """
        history = self.get_history()
        entry = next((item for item in history if item["id"] == image_id), None)
        
        if entry:
            # Construct absolute path for backend use
            # Assuming base_dir is relative to project root
            abs_path = os.path.abspath(os.path.join(self.base_dir, entry["filename"]))
            entry["local_path"] = abs_path
            return entry
        return None
