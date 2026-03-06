# audio_manager.py
import pygame
import os
import threading
import time
import numpy as np


class AudioManager:
    def __init__(self):
        pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=1024)
        self.current_music = None
        self.volume = 0.3  # Lower default volume (30%)
        self.sounds = {}
        self.music_playing = False
        self.music_type = None

        # Load sounds
        self.load_sounds()
        print(f"✓ Audio initialized with volume: {int(self.volume * 100)}%")

    def load_sounds(self):
        """Load smooth sound effects"""
        try:
            # Create a soft, pleasant eat sound
            self.create_soft_eat_sound()
            print("✓ Created smooth eat sound")
        except Exception as e:
            print(f"Error creating sounds: {e}")

    def create_soft_eat_sound(self):
        """Create a soft, pleasant eating sound"""
        sample_rate = 44100
        duration = 0.15

        t = np.linspace(0, duration, int(sample_rate * duration))

        # Soft chime with gentle frequencies
        freq1 = 523  # C5 - softer
        freq2 = 659  # E5 - softer
        freq3 = 784  # G5 - softer

        # Create a gentle chord
        wave = (np.sin(freq1 * 2 * np.pi * t) * 0.2 +
                np.sin(freq2 * 2 * np.pi * t) * 0.15 +
                np.sin(freq3 * 2 * np.pi * t) * 0.1)

        # Smooth envelope (gentle attack and decay)
        attack = np.linspace(0, 1, int(sample_rate * 0.02))
        decay = np.exp(-t * 15)  # Slower decay for smoother sound
        envelope = np.ones_like(t)
        envelope[:len(attack)] = attack
        envelope = envelope * decay

        wave = wave * envelope

        # Normalize and convert to 16-bit
        max_val = np.max(np.abs(wave))
        if max_val > 0:
            wave = wave * 0.8 / max_val  # Keep volume lower

        wave = wave * 32767
        wave = wave.astype(np.int16)

        # Make stereo
        stereo = np.array([wave, wave]).T

        self.sounds['eat'] = pygame.sndarray.make_sound(stereo)

    def create_soft_music_note(self, frequency, duration, volume=0.15):
        """Create a single soft music note"""
        sample_rate = 44100
        t = np.linspace(0, duration, int(sample_rate * duration))

        # Pure sine wave with soft envelope
        wave = np.sin(frequency * 2 * np.pi * t) * volume

        # Smooth envelope
        attack = np.linspace(0, 1, int(sample_rate * 0.01))
        decay = np.exp(-t * 8)
        envelope = np.ones_like(t)
        envelope[:len(attack)] = attack
        envelope = envelope * decay

        wave = wave * envelope

        # Convert to 16-bit
        wave = wave * 32767
        wave = wave.astype(np.int16)

        # Make stereo
        stereo = np.array([wave, wave]).T

        return pygame.sndarray.make_sound(stereo)

    def play_music(self, music_type, loop=True):
        """Play soft background music"""
        self.stop_music()
        self.music_type = music_type
        self.music_playing = True

        # Use synthesized music for softer control
        self.play_soft_synthesized_music(music_type)

    def play_soft_synthesized_music(self, music_type):
        """Play soft, pleasant synthesized music"""

        def play_music_loop():
            if music_type == 'game':
                # Game music - gentle background melody
                # Use softer pentatonic scale for pleasant sound
                notes = [
                    523, 587, 659, 784, 880,  # C5, D5, E5, G5, A5
                    523, 587, 659, 784, 880,
                    1047, 988, 880, 784, 659  # Higher octave
                ]
                note_duration = 0.3
                volume = 0.12  # Very soft for background
            else:
                # Menu music - very soft, relaxing
                notes = [
                    262, 294, 330, 349, 392, 440,  # C4, D4, E4, F4, G4, A4
                    262, 294, 330, 349, 392, 440,
                    523, 494, 440, 392, 349  # Higher octave
                ]
                note_duration = 0.4
                volume = 0.1  # Extremely soft for menu

            note_index = 0
            while self.music_playing and music_type == self.music_type:
                # Play current note
                note = notes[note_index % len(notes)]
                sound = self.create_soft_music_note(note, note_duration, volume)
                sound.set_volume(self.volume)
                sound.play()

                # Wait for note to finish with a small gap
                time.sleep(note_duration * 0.9)

                note_index += 1

                # Add occasional soft chord for variation
                if note_index % 8 == 0:
                    time.sleep(0.1)  # Brief pause

        threading.Thread(target=play_music_loop, daemon=True).start()

    def play_eat_sound(self):
        """Play soft eat sound effect"""
        if 'eat' in self.sounds and self.sounds['eat']:
            try:
                self.sounds['eat'].set_volume(self.volume * 0.8)  # Even softer for sound effects
                self.sounds['eat'].play()
            except:
                pass

    def stop_music(self):
        """Stop current music"""
        self.music_playing = False
        pygame.mixer.music.stop()
        pygame.mixer.stop()
        time.sleep(0.1)  # Small delay to ensure sounds stop

    def set_volume(self, volume):
        """Set volume with smooth transition (0.0 to 1.0)"""
        self.volume = max(0.05, min(0.5, volume))  # Limit to max 50% for ear comfort
        pygame.mixer.music.set_volume(self.volume)
        if 'eat' in self.sounds and self.sounds['eat']:
            self.sounds['eat'].set_volume(self.volume * 0.8)
        print(f"🎵 Volume: {int(self.volume * 100)}% (optimized for comfort)")

    def toggle_mute(self):
        """Toggle mute with smooth transition"""
        if self.volume > 0.05:
            self.prev_volume = self.volume
            self.set_volume(0)
            print("🔇 Muted")
        else:
            self.set_volume(getattr(self, 'prev_volume', 0.3))
            print(f"🔊 Unmuted, volume: {int(self.volume * 100)}%")