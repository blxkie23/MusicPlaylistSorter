
import random
from song import Song


class Playlist:
    """
    Represents a music playlist containing multiple songs.
    """

    def __init__(self, name):
        """Create a playlist with a name and an empty song collection."""
        self.name = name.strip()
        self.songs = []

    def add_song(self, song):
        """Add a Song object to the playlist."""

        if not isinstance(song, Song):
            raise TypeError("Only Song objects can be added.")

        self.songs.append(song)

    def remove_song(self, song_title):
        """Remove a song by its title."""

        for song in self.songs:
            if song.title.casefold() == song_title.strip().casefold():
                self.songs.remove(song)
                return True

        return False

    def find_song(self, song_title):
        """Find a song by its title."""

        for song in self.songs:
            if song.title.casefold() == song_title.strip().casefold():
                return song

        return None

    def sort_songs(self):
        """Sort songs alphabetically by title."""

        self.songs.sort(key=lambda song: song.title.casefold())

    def shuffle_songs(self):
        """Randomly rearrange the songs in the playlist."""

        random.shuffle(self.songs)

    def rename(self, new_name):
        """Change the playlist name."""

        if not new_name or not new_name.strip():
            raise ValueError("Playlist name cannot be empty.")

        self.name = new_name.strip()

    def get_song_count(self):
        """Return the number of songs in the playlist."""

        return len(self.songs)

    def to_dict(self):
        """Convert the playlist and its songs into dictionary data."""

        return {
            "name": self.name,
            "songs": [song.to_dict() for song in self.songs]
        }

    @classmethod
    def from_dict(cls, playlist_data):
        """Reconstruct a playlist from stored dictionary data."""

        playlist = cls(playlist_data["name"])

        for song_data in playlist_data.get("songs", []):
            playlist.add_song(Song.from_dict(song_data))

        return playlist

    def __str__(self):
        """Return a readable playlist description."""

        return f"{self.name} ({self.get_song_count()} songs)"
