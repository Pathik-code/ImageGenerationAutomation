# DreamCanvas AI 🎨

DreamCanvas AI is a powerful, interactive creative suite that transforms simple ideas into stunning visual masterpieces and publishes them directly to Instagram.

It combines the power of Large Language Models (LLMs) for brainstorming with state-of-the-art Image Generation models, wrapped in a user-friendly "Draft -> Review -> Publish" workflow.

## ✨ Key Features

*   **🧠 AI Brainstorming**: Input a vague concept (e.g., "flying car") and let the AI expand it into a vivid, descriptive scene.
*   **✍️ Interactive Prompt Refinement**:
    *   **Auto-Enhance**: Automatically adds professional lighting, camera, and style details.
    *   **Manual Refine**: Give instructions like "make it darker" or "add neon lights" to tweak the prompt.
*   **🚀 Parallel Workspaces**: Work on multiple concepts simultaneously! Launch dedicated workspaces in new browser tabs.
*   **🖼️ Multi-Model Support**:
    *   **Text/Caption**: Google Gemini 1.5 Flash (default) or OpenAI GPT-4.
    *   **Image**: OpenAI DALL-E 3 or Google Gemini (Imagen).
*   **📸 Instagram Integration**:
    *   **Auto-Captioning**: Generate engaging captions with relevant hashtags.
    *   **Direct Publishing**: Post your generated images to Instagram directly from the app.
*   **🔄 History & Retry**:
    *   View generation history.
    *   Retry generation with a "New Seed" to get variations of the same prompt.

## 🛠️ Tech Stack

*   **Frontend**: Streamlit (Python)
*   **Backend**: FastAPI (Python)
*   **AI Models**: OpenAI API, Google Gemini API
*   **Social**: Instagrapi

## 🚀 Getting Started

### Prerequisites

*   Python 3.10+
*   OpenAI API Key
*   Google Gemini API Key
*   Instagram Account (for publishing)

### Installation

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd BasicImageGenerationModel
    ```

2.  **Install Dependencies**:
    ```bash
    # Install Backend requirements
    pip install -r backend/requirements.txt

    # Install Frontend requirements
    pip install -r frontend/requirements.txt
    ```

3.  **Environment Setup**:
    Create a `.env` file in the root directory:
    ```env
    OPENAI_API_KEY=sk-...
    GOOGLE_API_KEY=AIza...
    INSTAGRAM_USERNAME=your_username
    INSTAGRAM_PASSWORD=your_password
    ```

### Running the Application

You need to run both the backend (API) and frontend (UI) servers.

**Option 1: Two Terminals**

*Terminal 1 (Backend):*
```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

*Terminal 2 (Frontend):*
```bash
streamlit run frontend/app.py
```

**Option 2: Parallel (Git Bash / Linux)**
```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 & streamlit run frontend/app.py
```

Access the app at: `http://localhost:8501`

## 📖 Usage Guide

1.  **Draft Concept**: Enter a short idea in the sidebar and click "Draft Concept".
2.  **Launch Workspace**: Click "Open Workspace" to start a dedicated session.
3.  **Review & Refine**:
    *   Edit the AI-generated prompt text manually.
    *   Use the "Refine" box to ask for changes (e.g., "Remove the people").
4.  **Generate**: Click "Generate Image" to create your artwork.
5.  **Publish**:
    *   Click "Generate Caption" to get an AI-written caption.
    *   Click "Publish to Instagram" to go live!

## ⚠️ Notes

*   **Instagram Login**: If you have 2FA enabled, you might need to approve the login on your mobile device when using the publishing feature for the first time.
*   **API Costs**: Usage of OpenAI DALL-E 3 and GPT-4 incurs costs. Gemini 1.5 Flash has a free tier.
