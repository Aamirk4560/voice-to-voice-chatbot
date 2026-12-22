import re
import tempfile
from functools import lru_cache

import gradio as gr
from gtts import gTTS, gTTSError
from gtts.lang import tts_langs

from llm import LLMError, ask

WHISPER_MODEL = "base"
SYSTEM_PROMPT = (
    "You are a friendly voice assistant. Reply in the user's language, in at most four short "
    "sentences. Your reply is read aloud, so do not use lists, tables, links or formatting."
)


@lru_cache(maxsize=1)
def load_whisper():
    import whisper

    return whisper.load_model(WHISPER_MODEL)


def transcribe(audio_path: str) -> tuple[str, str]:
    """Return the spoken text and its language code."""
    result = load_whisper().transcribe(audio_path)
    return result["text"].strip(), result["language"]


def speak(text: str, language: str) -> str:
    """Save the text as speech and return the file path."""
    if language == "zh":
        language = "zh-CN"
    if language not in tts_langs():
        language = "en"
    plain = re.sub(r"[*_#`]", "", text)
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as file:
        gTTS(plain, lang=language).write_to_fp(file)
    return file.name


def reply(audio_path: str | None) -> tuple[str, str, str | None]:
    if not audio_path:
        raise gr.Error("Record or upload a question first.")
    question, language = transcribe(audio_path)
    if not question:
        raise gr.Error("No speech was recognised. Please try again.")
    try:
        answer = ask(question, system=SYSTEM_PROMPT)
    except LLMError as error:
        raise gr.Error(str(error)) from error
    try:
        speech = speak(answer, language)
    except (gTTSError, AssertionError):
        gr.Warning("The reply could not be converted to speech.")
        speech = None
    return question, answer, speech


demo = gr.Interface(
    fn=reply,
    inputs=gr.Audio(sources=["microphone", "upload"], type="filepath", label="Your question"),
    outputs=[
        gr.Textbox(label="You said"),
        gr.Textbox(label="Reply"),
        gr.Audio(label="Spoken reply", autoplay=True),
    ],
    title="🎙️ Voice-to-Voice Chatbot",
    description="Ask a question out loud and hear the answer.",
    flagging_mode="never",
)

if __name__ == "__main__":
    demo.launch()
