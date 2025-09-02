import sounddevice as sd
import numpy as np
import whisper
import scipy.io.wavfile as wav
import keyboard
from rich import print


samplerate = 44100 # Hertz
channels = 1 # Mono recording
buffer = [] # Record small pieces of audio data
recording = False

# With the following function we will store the audio data in the buffer
# This makes it possible to stop or pause the recording with a keypress
def callback(indata, frames, time_info, status):
    if recording:
        buffer.append(indata.copy())


# Wait for the user to press 'F4' to start recording
print("[yellow]Druk op 'F4' to start the recording...[/yellow]")
keyboard.wait("F4") # Change the key if needed

# Uer pressed 'F4', start recording
print("[yellow]Recording... Press 'F4' again to stop the recording.[/yellow]")
recording = True

# Start the live audio stream, the callback function will be called for each audio block
with sd.InputStream(samplerate=samplerate, channels=channels, callback=callback):
    keyboard.wait("F4")
    recording = False
    print("[red]Recording stopped.[/red]")

# Compress the audio data to a single numpy array
audio_data = np.concatenate(buffer, axis=0)

# Turn it to a int16 if your cpu supports it
# audio_data = np.int16(audio_data * 32767)

# Store the audio data in a WAV file
output_file = "opname.wav"
wav.write(output_file, samplerate, audio_data)
print(f"[green]Audio data saved to '{output_file}'[/green]")


model = whisper.load_model("turbo")
result = model.transcribe(output_file, fp16=False)
print(f"[blue]Transcription: {result['text']}[/blue]")