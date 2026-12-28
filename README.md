# Python Mini Projects

Five small Python projects: two games, a chatbot, a voice assistant and an image tool.

| Project | What it does | Needs |
|---|---|---|
| `snake_game.py` | Snake with score, best score, and wall and self collisions | Python with Tk |
| `rock_paper_scissors.py` | Play against the computer, with a running score | Python only |
| `chat_bot.py` | Replies to keywords in your message | Python only |
| `voice_assistant.py` | Listens for simple phrases and speaks its replies | Microphone, internet, SpeechRecognition, PyAudio, pyttsx3 |
| `gif_creator.py` | Turns a set of images into an animated GIF | Pillow |

## How to run

```bash
pip install -r requirements.txt
python snake_game.py
python gif_creator.py image1.png image2.png -o output.gif --duration 500
```

Only the voice assistant and GIF creator need the installed packages.
