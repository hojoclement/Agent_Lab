---
title: AboutHojo
app_file: Resource.py
sdk: gradio
sdk_version: 4.44.1
---
# AI Chat Application

This is a web application with Python (Flask) backend and Angular frontend for chatting with Groq AI.

## Setup

1. Install Python dependencies: `pip install -r requirements.txt`
2. Install Node.js (if not installed) and Angular CLI: `npm install -g @angular/cli`
3. In the `angular` directory: `npm install`
4. Start the Python backend: `python app.py`
5. In another terminal, in the `angular` directory: `ng serve`
6. Open http://localhost:4200 for the Angular UI.

## Note

The API key is loaded from .env file. The backend runs on port 5000, frontend on 4200.