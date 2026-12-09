
import json
import os
import tempfile
import unittest

from file_handler import FileHandler
from playlist import Playlist
from song import Song


class TestFileHandler(unittest.TestCase):

    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()

        self.handler = FileHandler()

        self.playlist = Playlist("Amapiano Mix")
        self.playlist.add_song(
            Song("Water", "Tyla", "Amapiano")
        )

        self.playlists = [self.playlist]

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_save_and_load_playlists(self):
        original_storage = self.handler.storage_file

        try:
            self.handler.storage_file = os.path.join(
                self.temp_directory.name, "playlists.json"
            )

            self.handler.save_playlists(self.playlists)
            loaded = self.handler.load_playlists()

            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].name, "Amapiano Mix")
            self.assertEqual(loaded[0].songs[0].title, "Water")

        finally:
            self.handler.storage_file = original_storage

    def test_import_playlists(self):
        import_file = os.path.join(
            self.temp_directory.name, "import.json"
        )

        with open(import_file, "w", encoding="utf-8") as file:
            json.dump(
                [self.playlist.to_dict()],
                file
            )

        imported = self.handler.import_playlists(import_file)

        self.assertEqual(len(imported), 1)
        self.assertEqual(imported[0].name, "Amapiano Mix")

    def test_reject_missing_import_file(self):
        missing_file = os.path.join(
            self.temp_directory.name, "missing.json"
        )

        with self.assertRaises(FileNotFoundError):
            self.handler.import_playlists(missing_file)

    def test_reject_non_json_import_file(self):
        invalid_file = os.path.join(
            self.temp_directory.name, "playlist.txt"
        )

        with open(invalid_file, "w", encoding="utf-8") as file:
            file.write("Invalid playlist data")

        with self.assertRaises(ValueError):
            self.handler.import_playlists(invalid_file)

    def test_export_playlists(self):
        original_directory = self.handler.export_directory

        try:
            self.handler.export_directory = self.temp_directory.name

            export_path = self.handler.export_playlists(
                self.playlists
            )

            self.assertTrue(os.path.exists(export_path))

            with open(export_path, "r", encoding="utf-8") as file:
                content = file.read()

            self.assertIn("Amapiano Mix", content)
            self.assertIn("Water", content)
            self.assertIn("Tyla", content)

        finally:
            self.handler.export_directory = original_directory


if __name__ == "__main__":
    unittest.main()
