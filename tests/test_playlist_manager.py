
import unittest
from playlist_manager import PlaylistManager
from song import Song


class TestPlaylistManager(unittest.TestCase):

    def setUp(self):
        self.manager = PlaylistManager()

        self.playlist1 = self.manager.create_playlist("Amapiano Mix")
        self.playlist2 = self.manager.create_playlist("Afro House")

        self.playlist1.add_song(
            Song("Water", "Tyla", "Amapiano")
        )

        self.playlist1.add_song(
            Song("Tshwala Bam", "TitoM", "Amapiano")
        )

        self.playlist2.add_song(
            Song("Water", "Tyla", "Amapiano")
        )

    def test_create_playlist(self):
        self.assertEqual(len(self.manager.playlists), 2)

    def test_prevent_duplicate_playlist_names(self):
        with self.assertRaises(ValueError):
            self.manager.create_playlist("Amapiano Mix")

    def test_find_playlist(self):
        result = self.manager.find_playlist("afro House")

        self.assertIsNotNone(result)
        self.assertEqual(result.name, "Afro House")

    def test_rename_playlist(self):
        result = self.manager.rename_playlist(
            "Amapiano Mix",
            "My Favourite Music"
        )

        self.assertTrue(result)
        self.assertIsNotNone(
            self.manager.find_playlist("My Favourite Music")
        )

    def test_delete_playlist(self):
        result = self.manager.delete_playlist("Afro House")

        self.assertTrue(result)
        self.assertEqual(len(self.manager.playlists), 1)

    def test_sort_playlists(self):
        self.manager.sort_playlists()

        names = [
            playlist.name for playlist in self.manager.playlists
        ]

        self.assertEqual(names, ["Afro House", "Amapiano Mix"])

    def test_find_duplicate_songs(self):
        duplicates = self.manager.find_duplicate_songs()

        duplicate_key = ("water", "tyla")

        self.assertIn(duplicate_key, duplicates)
        self.assertEqual(
            len(duplicates[duplicate_key]["playlists"]),
            2
        )

    def test_no_duplicates(self):
        self.manager.playlists[1].songs.clear()

        duplicates = self.manager.find_duplicate_songs()

        self.assertNotIn(("water", "tyla"), duplicates)


if __name__ == "__main__":
    unittest.main()
