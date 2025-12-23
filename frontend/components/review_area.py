import streamlit as st
import requests

def render_review_area():
    st.markdown("### 2. Review & Refine")
    
    # Text Area for Prompt - EDITABLE
    # We use session state to track manual edits
    new_prompt = st.text_area(
        "Refine your prompt before generating:", 
        value=st.session_state.final_prompt, 
        height=150,
        key="review_prompt_area"
    )
    
    # Update session state if user types manually
    if new_prompt != st.session_state.final_prompt:
        st.session_state.final_prompt = new_prompt

    col_ref1, col_ref2 = st.columns([3, 1])
    
    with col_ref1:
        refine_instruction = st.text_input(
            "Refinement Instruction (Optional)", 
            placeholder="e.g., 'Make it darker', 'Add neon rain', 'Remove people'..."
        )

    with col_ref2:
        st.write("") # Spacer
        st.write("") 
        if st.button("✨ Refine Prompt", use_container_width=True):
            with st.spinner("Refining idea..."):
                try:
                    res = requests.post("http://localhost:8000/refine-text", json={
                        "description": st.session_state.final_prompt,
                        "instruction": refine_instruction if refine_instruction else None,
                        "model": "gemini" 
                    })
                    if res.status_code == 200:
                        refined = res.json()["refined_description"]
                        st.session_state.final_prompt = refined
                        st.rerun()
                    else:
                        st.error(f"Error: {res.text}")
                except Exception as e:
                    st.error(f"Connection Error: {str(e)}")

    st.write("") 
    st.write("") 
    if st.button("Generate Image 🎨", type="primary", use_container_width=True):
        st.session_state.step = "result"
        st.rerun()
