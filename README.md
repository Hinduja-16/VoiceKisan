# VoiceKisan 🌾

VoiceKisan is a voice-based farming assistance prototype designed to help farmers access basic crop information in English and Telugu.

## Features

- Simple web interface
- English and Telugu language options
- Crop-related responses for rice, tomato and cotton
- Telugu text-to-speech using Microsoft Edge TTS
- Audio response playback

## Technology Stack

- Python
- Flask
- HTML, CSS and JavaScript
- Edge TTS
- Docker

## Project Structure

    VoiceKisan/
    ├── app/
    │   ├── main.py
    │   ├── templates/
    │   └── static/
    │       ├── css/
    │       ├── js/
    │       └── audio/
    ├── requirements.txt
    ├── Dockerfile
    ├── .dockerignore
    ├── .gitignore
    └── README.md

## Run Locally

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

       pip install -r requirements.txt

4. Start the application:

       python app/main.py

5. Open http://127.0.0.1:5000

## Run with Docker

Build the image:

    docker build -t voicekisan .

Run the container:

    docker run -p 5000:5000 voicekisan

Open http://localhost:5000

## Notes

- Internet access is required for Edge TTS audio generation.
- This is a prototype providing basic crop-related information, not a replacement for professional agricultural advice.
