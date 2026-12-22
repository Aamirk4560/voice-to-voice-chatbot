import gradio as gr
import pytest
from gtts import gTTSError

import app
from llm import LLMError


@pytest.fixture(autouse=True)
def fake_services(monkeypatch):
    monkeypatch.setattr(app, "transcribe", lambda path: ("What is the capital of France?", "en"))
    monkeypatch.setattr(app, "ask", lambda question, system: "Paris.")
    monkeypatch.setattr(app, "speak", lambda text, language: "reply.mp3")


def test_reply():
    assert app.reply("question.wav") == ("What is the capital of France?", "Paris.", "reply.mp3")


def test_text_is_still_shown_when_speech_fails(monkeypatch):
    def fail(text, language):
        raise gTTSError("offline")

    monkeypatch.setattr(app, "speak", fail)
    assert app.reply("question.wav")[1:] == ("Paris.", None)


def test_missing_and_silent_audio(monkeypatch):
    with pytest.raises(gr.Error):
        app.reply(None)
    monkeypatch.setattr(app, "transcribe", lambda path: ("", "en"))
    with pytest.raises(gr.Error, match="No speech"):
        app.reply("silence.wav")


def test_llm_error_is_shown(monkeypatch):
    def fail(question, system):
        raise LLMError("GROQ_API_KEY is not set.")

    monkeypatch.setattr(app, "ask", fail)
    with pytest.raises(gr.Error, match="GROQ_API_KEY"):
        app.reply("question.wav")
