
from playlist import Playlist


class PlaylistManager:
    """
    Manages multiple playlists and provides operations
    that affect the playlist collection.
    """

    def __init__(self):
        """Initialise an empty collection of playlists."""
        self.playlists = []

    def create_playlist(self, name):
        """Create a new playlist if its name is unique."""

        if not name or not name.strip():
            raise ValueError("Playlist name cannot be empty.")

        if self.find_playlist(name):
            raise ValueError("A playlist with this name already exists.")

        playlist = Playlist(name)
        self.playlists.append(playlist)

        return playlist

    def find_playlist(self, name):
        """Find a playlist by name, ignoring letter case."""

        for playlist in self.playlists:
            if playlist.name.casefold() == name.strip().casefold():
                return playlist

        return None

    def rename_playlist(self, old_name, new_name):
        """Rename an existing playlist."""

        playlist = self.find_playlist(old_name)

        if playlist is None:
            return False

        existing = self.find_playlist(new_name)

        if existing is not None and existing is not playlist:
            raise ValueError("Another playlist already uses that name.")

        playlist.rename(new_name)
        return True

    def delete_playlist(self, name):
        """Delete a playlist and all its songs."""

        playlist = self.find_playlist(name)

        if playlist is None:
            return False

        self.playlists.remove(playlist)
        return True

    def sort_playlists(self):
        """Sort all playlists alphabetically by name."""

        self.playlists.sort(
            key=lambda playlist: playlist.name.casefold()
        )

    def get_all_playlists(self):
        """Return all playlists."""

        return self.playlists

    def find_duplicate_songs(self):
        """
        Identify duplicate songs using their title and artist.

        Returns a dictionary showing each duplicate song
        and the playlists containing it.
        """

        song_locations = {}

        for playlist in self.playlists:
            for song in playlist.songs:

                # Use a normalised title and artist as the identity
                song_key = (
                    song.title.strip().casefold(),
                    song.artist.strip().casefold()
                )

                if song_key not in song_locations:
                    song_locations[song_key] = {
                        "display_name": song.title,
                        "artist": song.artist,
                        "playlists": []
                    }

                if playlist.name not in song_locations[song_key]["playlists"]:
                    song_locations[song_key]["playlists"].append(
                        playlist.name
                    )

        # Keep only songs appearing more than once
        duplicates = {}

        for song_key, details in song_locations.items():
            total_occurrences = sum(
                1
                for playlist in self.playlists
                for song in playlist.songs
                if (
                    song.title.strip().casefold(),
                    song.artist.strip().casefold()
                ) == song_key
            )

            if total_occurrences > 1:
                duplicates[song_key] = details

        return duplicates
