# 🎙️ Voice-to-Voice Chatbot

A Gradio app that listens to a spoken question and answers out loud.

## Features

- Record a question or upload an audio file
- Replies in the language you speak
- Shows both the question and the reply as text

## How it works

1. OpenAI Whisper, running locally, turns speech into text and detects the language.
2. A language model on Groq writes a short reply.
3. Google Text-to-Speech (gTTS) reads the reply aloud.

## Getting started

You need Python 3.11 or newer.

Whisper needs [FFmpeg](https://ffmpeg.org/download.html). Install it first, for example with `sudo apt install ffmpeg` or `brew install ffmpeg`.

```bash
git clone https://github.com/Aamirk4560/voice-to-voice-chatbot.git
cd voice-to-voice-chatbot
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env      # then add your API key to .env
python app.py
```

The app opens at http://localhost:7860.

## API key

The key is read from an environment variable and is never stored in the code.

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Yes | Create one at https://console.groq.com/keys |
| `GROQ_MODEL` | No | Another [Groq model](https://console.groq.com/docs/models). The default is `openai/gpt-oss-20b` |

- **On your computer:** put the key in `.env`. Git ignores this file, so it is not uploaded.
- **On Hugging Face Spaces:** open the Space's **Settings**, then **Variables and secrets**, and add a **secret** named `GROQ_API_KEY`.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | The full voice pipeline and interface |
| `llm.py` | Groq API wrapper |
| `test_app.py`, `test_llm.py` | Tests |
| `.env.example` | Template for the API key |

## Tests

```bash
pip install pytest
python -m pytest
```

The tests need no API key and make no paid requests.

## Limitations

- The first question downloads the Whisper model (about 140 MB).
- The chatbot does not remember earlier questions.

## Author

Aamir Ali ([@Aamirk4560](https://github.com/Aamirk4560))
