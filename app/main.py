
import os
import uuid
import asyncio

from flask import Flask, render_template, request, jsonify
import edge_tts

app = Flask(__name__)

# Create audio folder automatically
AUDIO_FOLDER = os.path.join(app.static_folder, "audio")
os.makedirs(AUDIO_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json() or {}

    question = data.get("question", "").lower()
    language = data.get("language", "en-IN")

    if language == "te-IN":

        if "rice" in question or "వరి" in question:
            answer = "వరి పంటకు సరైన నీటి యాజమాన్యం అవసరం. పొలంలో తగినంత నీరు ఉండేలా చూసుకోండి."

        elif "tomato" in question or "టమాట" in question:
            answer = "టమాట పంటలో పురుగులు మరియు తెగుళ్లను క్రమం తప్పకుండా గమనించండి."

        elif "cotton" in question or "పత్తి" in question:
            answer = "పత్తి పంటను క్రమం తప్పకుండా పరిశీలించండి."

        else:
            answer = "దయచేసి మీ పంట పేరు మరియు సమస్య గురించి మరిన్ని వివరాలు తెలియజేయండి."

        # Generate Telugu speech
        voice = "te-IN-ShrutiNeural"
        filename = f"{uuid.uuid4().hex}.mp3"
        audio_path = os.path.join(AUDIO_FOLDER, filename)

        try:
            async def generate_audio():
                communicate = edge_tts.Communicate(
                    answer,
                    voice
                )
                await communicate.save(audio_path)

            asyncio.run(generate_audio())

            audio_url = f"/static/audio/{filename}"

        except Exception as error:
            print("Audio generation error:", error)
            audio_url = None

    else:

        if "rice" in question or "వరి" in question:
            answer = "Rice needs proper water management."

        elif "tomato" in question or "టమాట" in question:
            answer = "Monitor tomato plants for pests."

        elif "cotton" in question or "పత్తి" in question:
            answer = "Check cotton plants regularly for pests."

        else:
            answer = "Please provide more details about your crop."

        audio_url = None

    return jsonify({
        "answer": answer,
        "audio_url": audio_url
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)