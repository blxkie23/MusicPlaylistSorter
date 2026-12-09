
import json
import os
from playlist import Playlist


class FileHandler:
    """
    Handles saving, loading, importing and exporting playlist data.
    """

    def __init__(self):
        """Set up the application's data and export locations."""

        self.project_directory = os.path.dirname(
            os.path.abspath(__file__)
        )

        self.data_directory = os.path.join(
            self.project_directory, "data"
        )

        self.export_directory = os.path.join(
            self.project_directory, "exports"
        )

        self.storage_file = os.path.join(
            self.data_directory, "playlists.json"
        )

        # Create required directories if they do not exist
        os.makedirs(self.data_directory, exist_ok=True)
        os.makedirs(self.export_directory, exist_ok=True)

    def save_playlists(self, playlists):
        """Save all playlists to the JSON storage file."""

        playlist_data = [
            playlist.to_dict() for playlist in playlists
        ]

        with open(self.storage_file, "w", encoding="utf-8") as file:
            json.dump(playlist_data, file, indent=4)

        return True

    def load_playlists(self):
        """Load previously saved playlists from JSON storage."""

        if not os.path.exists(self.storage_file):
            return []

        with open(self.storage_file, "r", encoding="utf-8") as file:
            playlist_data = json.load(file)

        return [
            Playlist.from_dict(data) for data in playlist_data
        ]

    def import_playlists(self, file_path):
        """
        Import playlists from a user-selected JSON file.
        """

        if not os.path.isfile(file_path):
            raise FileNotFoundError("The selected file does not exist.")

        if not file_path.lower().endswith(".json"):
            raise ValueError("Only JSON playlist files are supported.")

        with open(file_path, "r", encoding="utf-8") as file:
            playlist_data = json.load(file)

        if not isinstance(playlist_data, list):
            raise ValueError("Invalid playlist file format.")

        return [
            Playlist.from_dict(data) for data in playlist_data
        ]

    def export_playlists(self, playlists, filename="playlist_export.txt"):
        """
        Export playlists and their songs into a readable text file.
        """

        if not filename.lower().endswith(".txt"):
            filename += ".txt"

        export_path = os.path.join(
            self.export_directory, filename
        )

        with open(export_path, "w", encoding="utf-8") as file:

            file.write("MUSIC PLAYLIST EXPORT\n")
            file.write("=====================\n\n")

            for playlist in playlists:

                file.write(f"Playlist: {playlist.name}\n")
                file.write("-" * 40 + "\n")

                if not playlist.songs:
                    file.write("No songs in this playlist.\n")

                for song in playlist.songs:
                    file.write(
                        f"{song.title} | {song.artist} | {song.genre}\n"
                    )

                file.write("\n")

        return export_path
