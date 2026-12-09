import unittest
from song import Song


class TestSong(unittest.TestCase):

    def setUp(self):
        self.song = Song(
            "Soweto",
            "Victony",
            "Afrobeats"
        )

    def test_song_details(self):
        self.assertEqual(self.song.title, "Soweto")
        self.assertEqual(self.song.artist, "Victony")
        self.assertEqual(self.song.genre, "Afrobeats")

    def test_update_song_details(self):
        self.song.update_details(
            title="New Song",
            artist="New Artist",
            genre="Amapiano"
        )

        self.assertEqual(self.song.title, "New Song")
        self.assertEqual(self.song.artist, "New Artist")
        self.assertEqual(self.song.genre, "Amapiano")

    def test_convert_song_to_dictionary(self):
        song_data = self.song.to_dict()

        self.assertEqual(song_data["title"], "Soweto")
        self.assertEqual(song_data["artist"], "Victony")

    def test_recreate_song_from_dictionary(self):
        song_data = self.song.to_dict()
        recreated_song = Song.from_dict(song_data)

        self.assertEqual(recreated_song.title, "Soweto")
        self.assertEqual(recreated_song.artist, "Victony")
        self.assertEqual(recreated_song.genre, "Afrobeats")

    def test_song_display(self):
        self.assertEqual(
            str(self.song),
            "Soweto - Victony (Afrobeats)"
        )


if __name__ == "__main__":
    unittest.main()
