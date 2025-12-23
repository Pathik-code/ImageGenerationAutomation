import streamlit as st

def render_control_panel():
    st.markdown("### 1. Concept")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        text_input = st.text_input(
            "Enter your idea", 
            placeholder="A futuristic city with flying cars...",
            key="text_input"
        )
    
    with col2:
        auto_generate = st.checkbox("Auto-Generate", key="auto_generate")
    
    col3, col4 = st.columns(2)
    with col3:
        text_model = st.selectbox("Text Model", ["gemini", "openai"], index=0, key="text_model_select")
    with col4:
        image_model = st.selectbox("Image Model", ["openai", "gemini"], index=0, key="image_model_select")

    import urllib.parse
    
    # Logic for launching workspace
    if st.button("Draft Concept 📝", type="primary", use_container_width=True):
        if not text_input and not auto_generate:
            st.error("Please enter an idea or select Auto-Generate.")
            return {
                "text": text_input, "auto": auto_generate, "generate": False, 
                "text_model": text_model, "image_model": image_model
            }
        
        # Construct URL
        base_url = "http://localhost:8501/"
        params = {
            "mode": "workspace",
            "prompt": text_input,
            "auto": "true" if auto_generate else "false",
            "text_model": text_model,
            "image_model": image_model
        }
        query_string = urllib.parse.urlencode(params)
        full_url = f"{base_url}?{query_string}"
        
        st.success("Draft Created! Click below to open workspace:")
        st.link_button("🚀 Open Workspace in New Tab", full_url, type="primary", use_container_width=True)
        
    return {
        "text": text_input,
        "auto": auto_generate,
        # We handle "generate" differently now to prevent main app logic from running
        "generate": False, 
        "text_model": text_model,
        "image_model": image_model
    }
