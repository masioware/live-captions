import pyaudio
import numpy as np

CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 2
RATE = 44100

p = pyaudio.PyAudio()

# Loop para encontrar dispositivo com loopback
loopback_index = None
for i in range(p.get_device_count()):
    info = p.get_device_info_by_index(i)
    print(info)
    if "loopback" in info["name"].lower() or "stereo mix" in info["name"].lower():
        loopback_index = i
        print(f"Using device: {info['name']}")
        break

if loopback_index is None:
    raise Exception(
        """No loopback device found.
        Try enabling 'Stereo Mix' or use a virtual audio cable."""
    )

stream = p.open(
    format=FORMAT,
    channels=CHANNELS,
    rate=RATE,
    input=True,
    input_device_index=loopback_index,
    frames_per_buffer=CHUNK
)

print("Recording system audio... (Press Ctrl+C to stop)")

try:
    while True:
        data = stream.read(CHUNK, exception_on_overflow=False)
        audio_np = np.frombuffer(data, dtype=np.int16)
        # Aqui você pode enviar para Whisper ou outra lib
except KeyboardInterrupt:
    print("Stopping...")

stream.stop_stream()
stream.close()
p.terminate()
