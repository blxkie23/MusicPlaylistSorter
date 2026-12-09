import os


class Song:
    """
    Represents an individual song in the music playlist system.
    """

    def __init__(self, title, artist, genre, audio_file_path=None):
        """
        Initialise a song with its details.

        audio_file_path is optional and points to the local music file.
        """

        self.title = title.strip()
        self.artist = artist.strip()
        self.genre = genre.strip()
        self.audio_file_path = audio_file_path

    def update_details(self, title=None, artist=None, genre=None):
        """Update the song's title, artist or genre."""

        if title:
            self.title = title.strip()

        if artist:
            self.artist = artist.strip()

        if genre:
            self.genre = genre.strip()

    def get_audio_file_path(self):
        """Return the full path to the audio file."""

        if not self.audio_file_path:
            return None

        if os.path.isabs(self.audio_file_path):
            return self.audio_file_path

        project_directory = os.path.dirname(os.path.abspath(__file__))

        relative_path = self.audio_file_path.replace("/", os.sep)

        return os.path.join(project_directory, relative_path)

    def has_audio_file(self):
        """Check whether the song's audio file exists."""

        full_path = self.get_audio_file_path()

        return full_path is not None and os.path.isfile(full_path)

    def to_dict(self):
        """
        Convert song details into a dictionary for file storage.

        Audio paths inside the project are saved as relative paths
        so the project can be moved to another computer.
        """

        stored_audio_path = self.audio_file_path

        if stored_audio_path:
            full_path = self.get_audio_file_path()

            project_directory = os.path.dirname(
                os.path.abspath(__file__)
            )

            try:
                relative_path = os.path.relpath(
                    full_path,
                    project_directory
                )

                # Only convert paths that are inside the project folder.
                if not relative_path.startswith(".."):
                    stored_audio_path = relative_path.replace(
                        os.sep, "/"
                    )

            except ValueError:
                # Keep the original path if it cannot be made relative.
                pass

        return {
            "title": self.title,
            "artist": self.artist,
            "genre": self.genre,
            "audio_file_path": stored_audio_path
        }

    @classmethod
    def from_dict(cls, song_data):
        """Reconstruct a Song object from stored dictionary data."""

        return cls(
            title=song_data["title"],
            artist=song_data["artist"],
            genre=song_data["genre"],
            audio_file_path=song_data.get("audio_file_path")
        )

    def __str__(self):
        """Return a readable representation of the song."""

        return f"{self.title} - {self.artist} ({self.genre})"