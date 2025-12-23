import streamlit as st
import requests
import os
import time

import sys
from pathlib import Path

# Add project root to sys.path to enable absolute imports
sys.path.append(str(Path(__file__).parent.parent))

# Import Components
from frontend.components.control_panel import render_control_panel
from frontend.components.status_console import render_status_console, update_status
from frontend.components.preview_area import render_preview_area
from frontend.components.review_area import render_review_area

# Page Config
st.set_page_config(
    page_title="DreamCanvas AI",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
def load_css():
    try:
        with open("frontend/styles.css", "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass

load_css()

# Session State Initialization
if "step" not in st.session_state:
    st.session_state.step = "input" # input, review, result
if "final_prompt" not in st.session_state:
    st.session_state.final_prompt = ""
if "image_url" not in st.session_state:
    st.session_state.image_url = ""
if "image_id" not in st.session_state:
    st.session_state.image_id = None
if "last_generated_prompt" not in st.session_state:
    st.session_state.last_generated_prompt = ""

# Workspace Logic (Parallel Tabs)
params = st.query_params
if "mode" in params and params["mode"] == "workspace":
    # If freshly loaded into workspace mode
    if st.session_state.step == "input" and not st.session_state.final_prompt:
        
        # Recover params
        prompt_input = params.get("prompt", "")
        model_text = params.get("text_model", "gemini")
        model_image = params.get("image_model", "openai")
        is_auto = params.get("auto", "false").lower() == "true"
        
        st.session_state.selected_image_model = model_image
        
        # Auto-Execute Concept Generation
        with st.status("🚀 Initializing Workspace...", expanded=True) as status:
            try:
                st.write("🧠 Reading concept data...")
                # If auto, we need to generate description first
                # If specific prompt, we might need to enhance, OR if it was already "enhanced" we'd pass it.
                # Assuming user passes RAW input here.
                
                final_input = "auto" if is_auto else prompt_input
                
                st.write("✨ Generating/Enhancing Draft...")
                
                # 1. Text Gen
                res_text = requests.post("http://localhost:8000/generate-text", json={
                    "prompt": final_input,
                    "model": model_text
                })
                if res_text.status_code != 200: raise Exception(res_text.text)
                description = res_text.json()["description"]
                
                # 2. Enhance
                res_enhance = requests.post("http://localhost:8000/enhance-prompt", json={
                    "description": description
                })
                if res_enhance.status_code != 200: raise Exception(res_enhance.text)
                
                st.session_state.final_prompt = res_enhance.json()["enhanced_prompt"]
                
                status.update(label="Workspace Ready!", state="complete", expanded=False)
                st.session_state.step = "review"
                # Rerun to switch to review mode clean
                st.rerun()
                
            except Exception as e:
                status.update(label="Initialization Failed", state="error")
                st.error(f"Error: {str(e)}")
                st.stop()

st.title("DreamCanvas AI 🎨")
st.markdown("#### *From Idea to Instagram in seconds.*")

# State Machine
if st.session_state.step == "input":
    # 1. Control Panel
    controls = render_control_panel()
    
    if controls["generate"]:
        if not controls["text"] and not controls["auto"]:
            st.error("Please enter an idea or select Auto-Generate.")
        else:
            status = render_status_console()
            try:
                # Step 1: Text Generation
                update_status(status, "🧠 Brainstorming with AI...")
                prompt_input = "auto" if controls["auto"] else controls["text"]
                
                # Save choice to session for image gen phase
                st.session_state.selected_image_model = controls["image_model"]
                
                res_text = requests.post("http://localhost:8000/generate-text", json={
                    "prompt": prompt_input,
                    "model": controls["text_model"]
                })
                
                if res_text.status_code != 200:
                    raise Exception(f"Text Gen Error: {res_text.text}")
                
                description = res_text.json()["description"]
                
                # Step 2: Enhance Prompt
                update_status(status, "✨ Enhancing details (lighting, style)...")
                res_enhance = requests.post("http://localhost:8000/enhance-prompt", json={
                    "description": description
                })
                
                if res_enhance.status_code != 200:
                    raise Exception(f"Enhance Error: {res_enhance.text}")
                
                st.session_state.final_prompt = res_enhance.json()["enhanced_prompt"]
                update_status(status, "Draft ready!", state="complete")
                time.sleep(0.5)
                
                # Transition to Review
                st.session_state.step = "review"
                st.rerun()
                
            except Exception as e:
                update_status(status, f"Error: {str(e)}", state="error")
                st.error(str(e))

elif st.session_state.step == "review":
    # 2. Review Area
    if st.button("⬅️ Back to Concept"):
        st.session_state.step = "input"
        st.rerun()
        
    render_review_area()

elif st.session_state.step == "result":
    # 3. Result Area
    # Check if we need to generate the image (if prompt changed or first run)
    if st.session_state.final_prompt != st.session_state.last_generated_prompt:
        
        # New Process Window/Box
        with st.status("🎨 Creating your Masterpiece...", expanded=True) as status:
            st.write("⚙️ Initializing AI Model...")
            time.sleep(0.5) 
            
            st.write("🖌️ Generating pixels based on prompt...")
            try:
                res_img = requests.post("http://localhost:8000/generate-image", json={
                    "prompt": st.session_state.final_prompt,
                    "model": st.session_state.get("selected_image_model", "openai")
                })
                
                if res_img.status_code != 200:
                    status.update(label="Generation Failed", state="error")
                    st.error(f"Image Gen Error: {res_img.text}")
                    if st.button("Back to Review"):
                        st.session_state.step = "review"
                        st.rerun()
                else:
                    st.write("💾 Saving to gallery...")
                    img_data = res_img.json()
                    st.session_state.image_url = img_data["local_url"]
                    st.session_state.image_id = img_data["id"]
                    st.session_state.last_generated_prompt = st.session_state.final_prompt
                    
                    status.update(label="Complete!", state="complete", expanded=False)
                    st.rerun() 
            except Exception as e:
                status.update(label="Error", state="error")
                st.error(f"Error: {str(e)}")
                if st.button("Back to Review"):
                    st.session_state.step = "review"
                    st.rerun()
    else:
        # Show Result
        render_preview_area(
            st.session_state.final_prompt,
            st.session_state.image_url,
            st.session_state.image_id
        )

# Sidebar Info
with st.sidebar:
    st.header("System Status")
    try:
        r = requests.get("http://localhost:8000/")
        if r.status_code == 200:
            st.success("🟢 Backend Online")
        else:
            st.error("🔴 Backend Error")
    except:
        st.warning("🟠 Backend Offline (Run uvicorn)")
    
    st.markdown("---")
    st.markdown("**History**")
    if st.button("Refresh History"):
        try:
            hist = requests.get("http://localhost:8000/history").json()
            for h in reversed(hist[-5:]):
                st.text(f"{h['timestamp'][:10]}")
                st.caption(f"{h['prompt'][:30]}...")
        except:
            st.warning("Could not fetch history")
