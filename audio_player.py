
import os
import pygame


class AudioPlayer:
    """
    Handles playback of local music files using pygame.
    """

    def __init__(self):
        """Initialise the audio playback system."""

        self.initialised = False
        self.current_file = None

        try:
            pygame.mixer.init()
            self.initialised = True

        except pygame.error as error:
            print(f"Audio system could not initialise: {error}")

    def play(self, file_path):
        """Play a local audio file."""

        if not self.initialised:
            print("Audio player is not available.")
            return False

        if not file_path or not os.path.isfile(file_path):
            print("Audio file could not be found.")
            return False

        try:
            pygame.mixer.music.load(file_path)
            pygame.mixer.music.play()

            self.current_file = file_path

            print(f"Now playing: {os.path.basename(file_path)}")
            return True

        except pygame.error as error:
            print(f"Unable to play audio: {error}")
            return False

    def pause(self):
        """Pause the currently playing song."""

        if self.initialised and pygame.mixer.music.get_busy():
            pygame.mixer.music.pause()
            return True

        return False

    def resume(self):
        """Resume a paused song."""

        if self.initialised:
            pygame.mixer.music.unpause()
            return True

        return False

    def stop(self):
        """Stop music playback."""

        if self.initialised:
            pygame.mixer.music.stop()
            self.current_file = None
            return True

        return False

    def is_playing(self):
        """Check whether music is currently playing."""

        if not self.initialised:
            return False

        return pygame.mixer.music.get_busy()

    def shutdown(self):
        """Release audio resources when the application closes."""

        if self.initialised:
            pygame.mixer.music.stop()
            pygame.mixer.quit()
            self.initialised = False

