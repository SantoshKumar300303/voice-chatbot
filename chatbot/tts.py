from TTS.api import TTS
import sounddevice as sd
import torch


device = "cuda" if torch.cuda.is_available() else "cpu"

print("Loading XTTS model...")

tts = TTS(
    model_name="tts_models/multilingual/multi-dataset/xtts_v2"
).to(device)

print("XTTS loaded successfully!")


def speak(text):

    wav = tts.tts(
        text=text,
        speaker_wav="voices/my_voice.wav",
        language="en"
    )

    sd.play(wav, samplerate=24000)
    sd.wait()