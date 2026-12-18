import io
import wave
import numpy as np
import sounddevice as sd
import speech_recognition as sr


def listen_voice(duration=3, mic_index=9):
    recognizer = sr.Recognizer()

    # Device ka sahi default sample rate (aksar 48000 Hz) automatically lena
    device_info = sd.query_devices(mic_index, "input")
    fs = int(device_info["default_samplerate"])

    print("Ab Boliye (3 seconds)...")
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
        print("Aawaz samajh nahi aayi.")
        return ""
    except sr.RequestError as e:
        print(f"Internet Error: {e}")
        return ""


command = listen_voice(mic_index=9)
print("Returned Text:", command)

