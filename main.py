import os
import base64
from flask import Flask, render_template, request, jsonify
import uuid

app = Flask(__name__)

# Pfad zum Ordner für die Audiodateien
AUDIO_FOLDER = 'audios'
if not os.path.exists(AUDIO_FOLDER):
    os.makedirs(AUDIO_FOLDER)

# Lade die Wörter aus der Text-Datei
def load_words():
    with open('words.txt', 'r', encoding='utf-8') as f:
        words = f.read().splitlines()
    return words

# Speichere das Audio auf dem Server
def save_audio(audio_data, word, username):
    # Sanitize username to prevent illegal file names
    username = username.replace(" ", "_").replace("/", "_").replace("\\", "_")
    filename = f"{word}_{username}.wav"
    file_path = os.path.join(AUDIO_FOLDER, filename)

    # Speichern der Audiodatei
    with open(file_path, 'wb') as audio_file:
        audio_file.write(audio_data)

    return file_path

# Lade die Wörter und gebe sie an das HTML-Template weiter
@app.route('/')
def index():
    words = load_words()  # Lade die Wörter
    return render_template('index.html', words=words)

# Route zum Speichern der Audiodatei
@app.route('/upload_audio', methods=['POST'])
def upload_audio():
    data = request.get_json()

    # Decode Base64 audio data
    audio_base64 = data['audio']
    audio_data = base64.b64decode(audio_base64)

    word = data['word']
    username = data['username']

    # Speichern der Audiodatei auf dem Server
    file_path = save_audio(audio_data, word, username)

    return jsonify({"message": "Audio erfolgreich gespeichert!", "file_path": file_path})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)