# create_sounds.py
import numpy as np
import wave
import struct
import os


def create_beep_sound(filename, frequency=880, duration=0.1, sample_rate=44100):
    """Create a simple beep sound file"""
    frames = int(duration * sample_rate)

    # Create sine wave
    t = np.linspace(0, duration, frames)
    wave_data = np.sin(frequency * 2 * np.pi * t)

    # Convert to 16-bit integers
    wave_data = wave_data * 32767 / np.max(np.abs(wave_data))
    wave_data = wave_data.astype(np.int16)

    # Write to WAV file
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)

        # Write frames
        for sample in wave_data:
            wav_file.writeframes(struct.pack('<h', sample))


# Create sounds directory if it doesn't exist
if not os.path.exists('sounds'):
    os.makedirs('sounds')

# Create eat sound
create_beep_sound('sounds/eat.wav', frequency=880, duration=0.1)
print("Created eat sound effect")