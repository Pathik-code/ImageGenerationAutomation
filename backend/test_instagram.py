import os
from instagrapi import Client
from dotenv import load_dotenv
import glob

# Load environment variables
load_dotenv()

def test_upload():
    print("--- Instagram API Test ---")
    
    # 1. Credentials
    username = os.getenv("INSTAGRAM_USERNAME")
    password = os.getenv("INSTAGRAM_PASSWORD")
    
    if not username or not password:
        print("❌ Error: INSTAGRAM_USERNAME or INSTAGRAM_PASSWORD not found in .env file.")
        print("Please add them to your .env file and try again.")
        return

    print(f"✅ Found credentials for user: {username}")

    # 2. Find Latest Image
    image_dir = "backend/static/images"
    # Get list of all png files
    list_of_files = glob.glob(f"{image_dir}/*.png")
    
    if not list_of_files:
        print(f"❌ Error: No images found in {image_dir}")
        return
        
    # Get the latest file based on creation time
    latest_image = max(list_of_files, key=os.path.getctime)
    print(f"✅ Found latest image: {latest_image}")

    # 3. Define Caption
    caption = (
        "Embrace the summer rain and let nature's beauty wash over you. 🌧️✨ "
        "In the midst of gentle droplets and vibrant wildflowers, find serenity and joy as you soak in the magical harmony of the moment. "
        "This red dress against a muted sky creates an enchanting scene where elegance meets the wild spirit of an open field. 🍃❤️ "
        "Celebrate the artistry of nature and the power of tranquility in every raindrop. "
        "#SummerRainMagic #NatureHarmony #VaporwaveVibes #GoldenHourGlow #WildflowerWonder "
        "#AIArtistry #MasterpieceMoments #NatureBeauty #RainyDayElegance #SereneScenes"
    )

    # 4. Authenticate
    cl = Client()
    print("🔄 Attempting to login (this may take a moment)...")
    try:
        cl.login(username, password)
        print("✅ Login successful!")
    except Exception as e:
        print(f"❌ Login Failed: {e}")
        print("Hint: If you have 2FA enabled, or if Instagram challenges the login, this might fail.")
        return

    # 5. Upload
    print("🔄 Uploading photo...")
    try:
        media = cl.photo_upload(
            latest_image,
            caption=caption
        )
        print("✅ Upload Successful!")
        print(f"🔗 Link: https://www.instagram.com/p/{media.code}/")
        print(f"🆔 Media ID: {media.pk}")
    except Exception as e:
        print(f"❌ Upload Failed: {e}")

if __name__ == "__main__":
    test_upload()
