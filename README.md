# MoodLens AI

## Project Description

MoodLens AI is an AI-powered application that analyzes
English text and identifies the emotions expressed in it.

The application detects six emotions: joy, sadness,
anger, fear, love, and surprise. It also displays
confidence scores for the detected emotions.

## AI Model

We use the Hugging Face model:
bhadresh-savani/distilbert-base-uncased-emotion

The model runs on a CPU and performs text classification.

## Technologies Used

- Python
- Hugging Face Transformers
- PyTorch
- Gradio
- Docker
- Docker Hub
- GitHub

## How to Run the Application

Run the following command:

```bash
docker run -p 7860:7860 vleraklinaku/moodlens-ai:1.0
```

Then open http://localhost:7860 in your browser.

Enter an English sentence and submit it to see
the detected emotions and confidence scores.

## Safety and Privacy

- Maximum input length of 500 characters.
- Empty inputs are rejected.
- Users should not enter personal or sensitive information.
- The application is designed not to store user inputs.
- The application is not a medical diagnostic tool.

## Cloud Deployment

MoodLens AI is successfully deployed on Render and is publicly accessible.

Live application: https://moodlens-ai-2gqo.onrender.com/

The application runs on a CPU using Docker and provides a Gradio interface for emotion classification.

## CONTRIBUTIONS

- Vlera Klinaku
- Orges Rysha
- Ari Bicaj

## CONTRIBUTIONS

- Vlera Klinaku: Python application development,
  AI model integration, and Gradio interface design.

- Orges Rysha: Dockerfile development, model
  packaging, containerization, and Docker Hub publishing.

- Ari Bicaj: Safety and privacy implementation,
  application testing, GitHub management, and documentation.

All team members collaborated on cloud deployment
attempts, troubleshooting, and presentation preparation.

## Course Information

Course: NSSA-102 AI & Contemporary Computing
University: RIT Kosovo
Semester: Fall 2026
