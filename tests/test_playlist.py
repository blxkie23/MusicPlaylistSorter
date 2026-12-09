
import unittest
from playlist import Playlist
from song import Song


class TestPlaylist(unittest.TestCase):

    def setUp(self):
        self.playlist = Playlist("My Music")

        self.song1 = Song("Zulu", "Artist A", "Amapiano")
        self.song2 = Song("Alpha", "Artist B", "AfroTech")
        self.song3 = Song("Bravo", "Artist C", "Deep House")

        self.playlist.add_song(self.song1)
        self.playlist.add_song(self.song2)
        self.playlist.add_song(self.song3)

    def test_add_song(self):
        self.assertEqual(self.playlist.get_song_count(), 3)

    def test_remove_song(self):
        result = self.playlist.remove_song("Zulu")

        self.assertTrue(result)
        self.assertEqual(self.playlist.get_song_count(), 2)

    def test_find_song(self):
        found_song = self.playlist.find_song("Alpha")

        self.assertIsNotNone(found_song)
        self.assertEqual(found_song.artist, "Artist B")

    def test_sort_songs(self):
        self.playlist.sort_songs()

        titles = [song.title for song in self.playlist.songs]

        self.assertEqual(titles, ["Alpha", "Bravo", "Zulu"])

    def test_rename_playlist(self):
        self.playlist.rename("Afro House")

        self.assertEqual(self.playlist.name, "Afro House")

    def test_playlist_dictionary_conversion(self):
        data = self.playlist.to_dict()
        recreated = Playlist.from_dict(data)

        self.assertEqual(recreated.name, "My Music")
        self.assertEqual(recreated.get_song_count(), 3)

    def test_reject_invalid_song(self):
        with self.assertRaises(TypeError):
            self.playlist.add_song("Not a song object")

    def test_reject_empty_playlist_name(self):
        with self.assertRaises(ValueError):
            self.playlist.rename("   ")


if __name__ == "__main__":
    unittest.main()
