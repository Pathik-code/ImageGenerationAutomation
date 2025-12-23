import streamlit as st
import requests
import time

def render_preview_area(final_prompt, image_url, image_id):
    st.markdown("### 3. Result")
    
    st.text_area("Final Enhanced Prompt", value=final_prompt, height=100, disabled=True)
    
    if image_url:
        # Resolve full URL if relative path
        if image_url.startswith("/"):
            full_url = f"http://localhost:8000{image_url}"
        else:
            full_url = image_url

        # Display image (width="stretch" replaces deprecated use_container_width=True)
        st.image(full_url, caption="Generated Image", width="stretch")
        
        # Download Logic
        try:
            img_data = requests.get(full_url).content
            st.download_button(
                label="Download Image",
                data=img_data,
                file_name="generated_image.png",
                mime="image/png",
                use_container_width=True
            )
        except:
            pass # Silent fail for download button if backend not reachable

        st.markdown("---")
        st.markdown("### 4. Instagram Publishing")

        # Initialize session state for caption if not exists
        if "caption_draft" not in st.session_state:
            st.session_state.caption_draft = ""

        col_cap1, col_cap2 = st.columns([3, 1])
        
        with col_cap2:
            caption_model = st.selectbox("Caption Model", ["gemini", "openai"], key="acc_caption_model")
            
            if st.button("✨ Generate Caption", use_container_width=True):
                with st.spinner("Writing caption..."):
                    try:
                        res = requests.post("http://localhost:8000/generate-caption", json={
                            "description": final_prompt,
                            "model": caption_model
                        })
                        if res.status_code == 200:
                            st.session_state.caption_draft = res.json()["caption"]
                            st.rerun()
                        else:
                            st.error(f"Error: {res.text}")
                    except Exception as e:
                        st.error(f"Connection Error: {str(e)}")

        with col_cap1:
            caption_to_publish = st.text_area(
                "Review Caption & Hashtags", 
                value=st.session_state.caption_draft, 
                height=150,
                placeholder="Click 'Generate Caption' to get AI suggestions..."
            )

        col_final1, col_final2 = st.columns(2)
        with col_final1:
            if st.button("Publish to Instagram 📸", use_container_width=True, type="primary"):
                if not caption_to_publish:
                    st.warning("Please generate or write a caption first.")
                else:
                    # Instagram Process Box
                    with st.status("📸 Publishing to Instagram...", expanded=True) as status:
                        st.write("🔐 Authenticating with Instagram...")
                        time.sleep(1) # Visual pacing
                        st.write("🚀 Uploading media and caption...")
                        
                        try:
                            res = requests.post("http://localhost:8000/publish", json={
                                "image_id": image_id,
                                "caption": caption_to_publish
                            })
                            
                            if res.status_code == 200:
                                res_json = res.json()
                                post_url = res_json.get("post_url", "#")
                                status.update(label="Published Successfully! 🎉", state="complete", expanded=True)
                                st.success(f"Live at: {post_url}")
                                st.balloons()
                            else:
                                status.update(label="Publish Failed ❌", state="error", expanded=True)
                                st.error(f"Failed: {res.text}")
                        except Exception as e:
                            status.update(label="Connection Error ⚠️", state="error")
                            st.error(f"Error: {str(e)}")
                            
        with col_final2:
            col_retry1, col_retry2 = st.columns(2)
            with col_retry1:
                if st.button("🔄 Modify Prompt", use_container_width=True):
                    st.session_state.step = "review"
                    st.rerun()
            with col_retry2:
                if st.button("🎲 New Seed (Retry)", use_container_width=True):
                    # Force regenerate with same prompt but new seed (backend handles seed randomness)
                    # We just invalidate the last generated prompt to trigger regen in app.py
                    st.session_state.last_generated_prompt = "" 
                    st.rerun()
