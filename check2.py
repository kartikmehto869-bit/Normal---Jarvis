import io
import wave
import numpy as np
import sounddevice as sd
import speech_recognition as sr


def listen_voice(duration=4, mic_index=9):
    recognizer = sr.Recognizer()

    # Device ka sahi default sample rate (aksar 48000 Hz) automatically lena
    device_info = sd.query_devices(mic_index, "input")
    fs = int(device_info["default_samplerate"])

    print("LISTENING...")
    recording = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=1,
        dtype="int16",
        device=mic_index,
    )
    sd.wait()

    volume = np.abs(recording).mean()
    print(f"Mic Volume Level: {volume:.2f}")

    wav_io = io.BytesIO()
    with wave.open(wav_io, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(fs)
        wf.writeframes(recording.tobytes())

    wav_io.seek(0)

    with sr.AudioFile(wav_io) as source:
        audio_data = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio_data, language="en-IN")
        return text
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        
        return "internet error"

def Listen (a=None):
    import soundcorrection as ai
    if a ==None:
        a=listen_voice()
    return(ai.ask_jarvis(a))








