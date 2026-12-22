# Changelog

## First GitHub version

Changes from the original [Hugging Face Space](https://huggingface.co/spaces/aamirk4560/Voice-to-voice_chatbot):

- Replies are spoken in the language of the question. Before, speech was always English.
- Replies are kept short and free of formatting, so they sound natural.
- Each reply gets its own audio file, so simultaneous users no longer overwrite each other.
- Errors are shown as messages. Before, they were passed on as if they were audio files.
- Removed the API key from the files, and replaced the AI model that Groq has shut down.
- Added tests.
