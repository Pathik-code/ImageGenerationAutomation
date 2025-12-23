import os
from instagrapi import Client
from dotenv import load_dotenv

# Ensure env vars are loaded
load_dotenv()

class InstagramPublishingService:
    def __init__(self):
        self.username = os.getenv("INSTAGRAM_USERNAME")
        self.password = os.getenv("INSTAGRAM_PASSWORD")
        self.client = Client()
        self.is_logged_in = False

    def _login(self):
        """
        Attempts to login to Instagram.
        Returns True if successful, False otherwise.
        """
        if self.is_logged_in:
            return True
            
        if not self.username or not self.password:
            print("❌ Instagram credentials missing.")
            return False

        try:
            print(f"🔄 Logging in as {self.username}...")
            self.client.login(self.username, self.password)
            self.is_logged_in = True
            print("✅ Login successful!")
            return True
        except Exception as e:
            print(f"❌ Login Failed: {e}")
            return False

    def publish_post(self, image_path: str, caption: str) -> dict:
        """
        Publishes an image to Instagram.
        """
        if not self._login():
            return {
                "status": "error",
                "message": "Authentication failed. Check credentials."
            }

        try:
            # Ensure path is absolute or correct relative to execution context
            # image_path passed from main.py is likely relative "backend/static/images/..."
            if not os.path.exists(image_path):
                # Try correcting path if running from project root
                if os.path.exists(os.path.join(os.getcwd(), image_path)):
                    image_path = os.path.join(os.getcwd(), image_path)
                else:
                    return {"status": "error", "message": f"Image file not found: {image_path}"}

            print(f"🔄 Uploading {image_path}...")
            media = self.client.photo_upload(
                image_path,
                caption=caption
            )
            
            post_url = f"https://www.instagram.com/p/{media.code}/"
            print(f"✅ Uploaded: {post_url}")
            
            return {
                "status": "success",
                "platform": "instagram",
                "post_id": media.pk,
                "post_url": post_url,
                "timestamp": "now"
            }
        except Exception as e:
            print(f"❌ Upload Error: {e}")
            return {
                "status": "error",
                "message": str(e)
            }
