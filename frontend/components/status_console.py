import streamlit as st
import time

def render_status_console():
    return st.status("Processing...", expanded=True)

def update_status(status_container, message, state="running"):
    """
    Updates the status container.
    state: "running", "complete", "error"
    """
    if status_container:
        status_container.write(message)
        if state == "complete":
            status_container.update(label="Complete!", state="complete", expanded=False)
        elif state == "error":
            status_container.update(label="Error", state="error", expanded=True)
