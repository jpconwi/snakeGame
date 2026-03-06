# generate_sounds.py
import wave
import struct
import math
import os


def create_wav_file(filename, frequency=880, duration=0.1, sample_rate=44100):
    """Create a simple WAV file with a sine wave"""
    # Create sounds directory if it doesn't exist
    os.makedirs('sounds', exist_ok=True)

    # Generate samples
    frames = int(duration * sample_rate)
    values = []

    for i in range(frames):
        t = float(i) / sample_rate
        # Create a nice "chime" sound with two frequencies
        value = (math.sin(2 * math.pi * frequency * t) * 0.5 +
                 math.sin(2 * math.pi * frequency * 1.5 * t) * 0.3)

        # Add envelope
        envelope = math.exp(-t * 20)
        value *= envelope

        # Convert to 16-bit integer
        packed_value = struct.pack('h', int(value * 32767))
        values.append(packed_value)

    # Write to WAV file
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(b''.join(values))


# Create the eat sound
create_wav_file('sounds/eat.wav', frequency=880, duration=0.1)
print("Created eat.wav in sounds directory")