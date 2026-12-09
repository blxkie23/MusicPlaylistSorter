
import os
from colorama import init, Fore, Style

from authentication import UserAuthenticator
from song import Song
from playlist_manager import PlaylistManager
from file_handler import FileHandler
from audio_player import AudioPlayer


class MusicPlaylistApp:
    """
    Main application class for the Music Playlist Sorter.

    Handles user interaction, authentication, playlist operations,
    file management and music playback.
    """

    def __init__(self):
        init(autoreset=True)

        self.authenticator = UserAuthenticator()
        self.playlist_manager = PlaylistManager()
        self.file_handler = FileHandler()
        self.audio_player = AudioPlayer()

        # Load previously saved playlists.
        try:
            self.playlist_manager.playlists = (
                self.file_handler.load_playlists()
            )

            # Save paths in portable, project-relative format.
            self.save_playlists()

        except (OSError, ValueError, KeyError, TypeError) as error:
            print(Fore.RED + f"Could not load saved playlists: {error}")

    def display_welcome(self):
        """Display the application welcome screen."""

        print(Fore.CYAN + "=" * 65)
        print(Fore.CYAN + Style.BRIGHT + "             MUSIC PLAYLIST SORTER")
        print(Fore.CYAN + "=" * 65)
        print(Fore.WHITE + "Manage, organise and play your music playlists.")
        print(Fore.CYAN + "=" * 65)

    def login_screen(self):
        """Authenticate the user before allowing access."""

        print(Fore.CYAN + "\n========== USER LOGIN ==========")

        while True:
            username = input("Enter username: ").strip()
            password = input("Enter password: ")

            successful, message = self.authenticator.login(
                username, password
            )

            if successful:
                print(Fore.GREEN + message)
                return True

            print(Fore.RED + message)

            if self.authenticator.lockout_until is not None:
                return False

    def display_menu(self):
        """Display the main application menu."""

        print(Fore.CYAN + "\n" + "=" * 60)
        print(Fore.CYAN + Style.BRIGHT + "                  MAIN MENU")
        print(Fore.CYAN + "=" * 60)

        menu_options = [
            "1. View playlists",
            "2. Create playlist",
            "3. Add song to playlist",
            "4. Edit song details",
            "5. Rename playlist",
            "6. Delete playlist",
            "7. Remove song from playlist",
            "8. Identify duplicate songs",
            "9. Sort playlists by name",
            "10. Sort songs in all playlists",
            "11. Shuffle songs in all playlists",
            "12. Import playlists from file",
            "13. Export playlists to text file",
            "14. Play music",
            "15. Exit"
        ]

        for option in menu_options:
            print(Fore.WHITE + option)

        print(Fore.CYAN + "=" * 60)

        return input("Select an option (1-15): ").strip()

    def save_playlists(self):
        """Save all playlists to persistent JSON storage."""

        try:
            self.file_handler.save_playlists(
                self.playlist_manager.get_all_playlists()
            )
            return True

        except (OSError, TypeError, ValueError) as error:
            print(Fore.RED + f"Could not save playlists: {error}")
            return False

    def view_playlists(self):
        """Display all playlists and their songs."""

        print(Fore.CYAN + "\n========== YOUR PLAYLISTS ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "No playlists have been created yet.")
            return

        for playlist_index, playlist in enumerate(playlists, start=1):
            print(Fore.GREEN + f"\n{playlist_index}. {playlist.name}")
            print(Fore.WHITE + f"   Total songs: {playlist.get_song_count()}")

            if not playlist.songs:
                print(Fore.YELLOW + "   This playlist is empty.")
            else:
                for song_index, song in enumerate(
                    playlist.songs, start=1
                ):
                    print(Fore.WHITE + f"   {song_index}. {song}")

    def create_playlist(self):
        """Create a new playlist."""

        print(Fore.CYAN + "\n========== CREATE PLAYLIST ==========")

        playlist_name = input("Enter the new playlist name: ").strip()

        try:
            playlist = self.playlist_manager.create_playlist(
                playlist_name
            )

            self.save_playlists()

            print(
                Fore.GREEN
                + f"Playlist '{playlist.name}' created successfully."
            )

        except ValueError as error:
            print(Fore.RED + str(error))

    def add_song(self):
        """Add a song to a selected playlist."""

        print(Fore.CYAN + "\n========== ADD SONG TO PLAYLIST ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "Create a playlist first.")
            return

        self.view_playlists()

        playlist_name = input(
            "\nEnter the playlist name: "
        ).strip()

        playlist = self.playlist_manager.find_playlist(playlist_name)

        if playlist is None:
            print(Fore.RED + "Playlist not found.")
            return

        title = input("Enter song name: ").strip()
        artist = input("Enter singer/artist name: ").strip()
        genre = input("Enter song genre: ").strip()

        if not title or not artist or not genre:
            print(Fore.RED + "Song name, artist and genre are required.")
            return

        audio_path = input(
            "Enter the audio file path (or press Enter to skip): "
        ).strip()

        if audio_path:
            audio_path = audio_path.strip('"').strip("'")

            if not os.path.isabs(audio_path):
                audio_path = os.path.join(
                    self.file_handler.project_directory,
                    audio_path
                )

            if not os.path.isfile(audio_path):
                print(
                    Fore.YELLOW
                    + "Audio file not found. Song will be added "
                      "without a playable audio file."
                )
                audio_path = None

        else:
            audio_path = None

        song = Song(title, artist, genre, audio_path)

        playlist.add_song(song)
        self.save_playlists()

        print(
            Fore.GREEN
            + f"'{title}' was successfully added to "
              f"'{playlist.name}'."
        )

    def edit_song_details(self):
        """Edit the details of a song in a selected playlist."""

        print(Fore.CYAN + "\n========== EDIT SONG DETAILS ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "No playlists available.")
            return

        self.view_playlists()

        playlist_name = input(
            "\nEnter the playlist name: "
        ).strip()

        playlist = self.playlist_manager.find_playlist(playlist_name)

        if playlist is None:
            print(Fore.RED + "Playlist not found.")
            return

        if not playlist.songs:
            print(Fore.YELLOW + "This playlist has no songs.")
            return

        song_title = input("Enter the current song name: ").strip()

        song = playlist.find_song(song_title)

        if song is None:
            print(Fore.RED + "Song not found.")
            return

        print(Fore.WHITE + "\nPress Enter to keep the current detail.")

        new_title = input(
            f"New song name [{song.title}]: "
        ).strip()

        new_artist = input(
            f"New artist name [{song.artist}]: "
        ).strip()

        new_genre = input(
            f"New genre [{song.genre}]: "
        ).strip()

        song.update_details(
            title=new_title or None,
            artist=new_artist or None,
            genre=new_genre or None
        )

        self.save_playlists()

        print(Fore.GREEN + "Song details updated successfully.")

    def rename_playlist(self):
        """Rename an existing playlist."""

        print(Fore.CYAN + "\n========== RENAME PLAYLIST ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "No playlists available.")
            return

        self.view_playlists()

        old_name = input(
            "\nEnter the current playlist name: "
        ).strip()

        new_name = input("Enter the new playlist name: ").strip()

        try:
            renamed = self.playlist_manager.rename_playlist(
                old_name, new_name
            )

            if renamed:
                self.save_playlists()
                print(Fore.GREEN + "Playlist renamed successfully.")
            else:
                print(Fore.RED + "Playlist not found.")

        except ValueError as error:
            print(Fore.RED + str(error))

    def delete_playlist(self):
        """Delete a playlist and all its songs."""

        print(Fore.CYAN + "\n========== DELETE PLAYLIST ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "No playlists available.")
            return

        self.view_playlists()

        playlist_name = input(
            "\nEnter the playlist name to delete: "
        ).strip()

        playlist = self.playlist_manager.find_playlist(playlist_name)

        if playlist is None:
            print(Fore.RED + "Playlist not found.")
            return

        confirmation = input(
            f"Are you sure you want to delete '{playlist.name}'? (yes/no): "
        ).strip().casefold()

        if confirmation == "yes":
            self.playlist_manager.delete_playlist(playlist_name)
            self.save_playlists()
            print(Fore.GREEN + "Playlist deleted successfully.")
        else:
            print(Fore.YELLOW + "Deletion cancelled.")

    def remove_song(self):
        """Remove a selected song from a playlist."""

        print(Fore.CYAN + "\n========== REMOVE SONG FROM PLAYLIST ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "No playlists available.")
            return

        self.view_playlists()

        playlist_name = input(
            "\nEnter the playlist name: "
        ).strip()

        playlist = self.playlist_manager.find_playlist(playlist_name)

        if playlist is None:
            print(Fore.RED + "Playlist not found.")
            return

        if not playlist.songs:
            print(Fore.YELLOW + "This playlist has no songs.")
            return

        song_title = input(
            "Enter the song name to remove: "
        ).strip()

        removed = playlist.remove_song(song_title)

        if removed:
            self.save_playlists()
            print(Fore.GREEN + "Song removed successfully.")
        else:
            print(Fore.RED + "Song not found in this playlist.")

    def identify_duplicates(self):
        """Identify duplicate songs across all playlists."""

        print(Fore.CYAN + "\n========== IDENTIFY DUPLICATE SONGS ==========")

        duplicates = self.playlist_manager.find_duplicate_songs()

        if not duplicates:
            print(Fore.GREEN + "No duplicate songs were found.")
            return

        print(Fore.YELLOW + f"\nFound {len(duplicates)} duplicated song(s):")

        for details in duplicates.values():
            print(
                Fore.GREEN
                + f"\nSong: {details['display_name']}"
            )

            print(Fore.WHITE + f"Artist: {details['artist']}")

            print(Fore.WHITE + "Found in playlists:")

            for playlist_name in details["playlists"]:
                print(Fore.WHITE + f"   - {playlist_name}")

    def sort_playlists(self):
        """Sort all playlists alphabetically by name."""

        print(Fore.CYAN + "\n========== SORT PLAYLISTS ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "No playlists available.")
            return

        self.playlist_manager.sort_playlists()
        self.save_playlists()

        print(Fore.GREEN + "Playlists sorted alphabetically.")

        for index, playlist in enumerate(playlists, start=1):
            print(Fore.WHITE + f"{index}. {playlist.name}")

    def sort_songs(self):
        """Sort songs alphabetically in every playlist."""

        print(Fore.CYAN + "\n========== SORT SONGS IN ALL PLAYLISTS ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "No playlists available.")
            return

        total_songs = 0

        for playlist in playlists:
            playlist.sort_songs()
            total_songs += playlist.get_song_count()

            print(Fore.GREEN + f"\n{playlist.name}:")

            if not playlist.songs:
                print("   No songs to sort.")
            else:
                for index, song in enumerate(playlist.songs, start=1):
                    print(Fore.WHITE + f"   {index}. {song}")

        self.save_playlists()

        print(
            Fore.GREEN
            + f"\nAll playlists sorted successfully. "
              f"Total songs processed: {total_songs}"
        )

    def shuffle_songs(self):
        """Shuffle songs in every playlist."""

        print(Fore.CYAN + "\n========== SHUFFLE SONGS IN ALL PLAYLISTS ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "No playlists available.")
            return

        shuffled_count = 0
        skipped_count = 0

        for playlist in playlists:

            if len(playlist.songs) >= 2:
                playlist.shuffle_songs()
                shuffled_count += 1

                print(Fore.GREEN + f"\n{playlist.name} shuffled:")

                for index, song in enumerate(playlist.songs, start=1):
                    print(Fore.WHITE + f"   {index}. {song}")

            else:
                skipped_count += 1

                print(
                    Fore.YELLOW
                    + f"\n{playlist.name}: "
                      "At least two songs are needed to shuffle."
                )

        self.save_playlists()

        print(
            Fore.GREEN
            + f"\nShuffling completed. "
              f"Playlists shuffled: {shuffled_count}. "
              f"Playlists skipped: {skipped_count}."
        )

    def import_playlists(self):
        """Import playlists from an external JSON file."""

        print(Fore.CYAN + "\n========== IMPORT PLAYLISTS ==========")

        file_path = input(
            "Enter the path to the JSON playlist file: "
        ).strip()

        if not file_path:
            print(Fore.YELLOW + "No file path provided.")
            return

        file_path = file_path.strip('"').strip("'")

        if not os.path.isabs(file_path):
            file_path = os.path.join(
                self.file_handler.project_directory,
                file_path
            )

        try:
            imported_playlists = self.file_handler.import_playlists(
                file_path
            )

            added_count = 0
            skipped_count = 0

            for playlist in imported_playlists:

                if self.playlist_manager.find_playlist(playlist.name):
                    print(
                        Fore.YELLOW
                        + f"Skipped existing playlist: {playlist.name}"
                    )
                    skipped_count += 1
                    continue

                self.playlist_manager.playlists.append(playlist)
                added_count += 1

            if added_count > 0:
                self.save_playlists()

            print(Fore.GREEN + "\nImport completed.")
            print(Fore.WHITE + f"Playlists imported: {added_count}")
            print(Fore.WHITE + f"Playlists skipped: {skipped_count}")

        except FileNotFoundError as error:
            print(Fore.RED + f"Import failed: {error}")

        except (ValueError, OSError, KeyError, TypeError) as error:
            print(Fore.RED + f"Import failed: {error}")

    def export_playlists(self):
        """Export playlists and their songs into a readable text file."""

        print(Fore.CYAN + "\n========== EXPORT PLAYLISTS ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "No playlists available to export.")
            return

        filename = input(
            "Enter export filename (press Enter for default): "
        ).strip()

        if not filename:
            filename = "playlist_export.txt"

        try:
            export_path = self.file_handler.export_playlists(
                playlists, filename
            )

            print(Fore.GREEN + "\nPlaylists exported successfully.")
            print(Fore.WHITE + f"Saved to: {export_path}")

        except (OSError, ValueError) as error:
            print(Fore.RED + f"Export failed: {error}")

    def play_music(self):
        """Play a selected local music file from a playlist."""

        print(Fore.CYAN + "\n========== MUSIC PLAYER ==========")

        playlists = self.playlist_manager.get_all_playlists()

        if not playlists:
            print(Fore.YELLOW + "No playlists available.")
            return

        self.view_playlists()

        playlist_name = input(
            "\nEnter the playlist name: "
        ).strip()

        playlist = self.playlist_manager.find_playlist(playlist_name)

        if playlist is None:
            print(Fore.RED + "Playlist not found.")
            return

        if not playlist.songs:
            print(Fore.YELLOW + "This playlist has no songs.")
            return

        print(Fore.CYAN + f"\nSongs in {playlist.name}:")

        for index, song in enumerate(playlist.songs, start=1):
            if song.has_audio_file():
                status = Fore.GREEN + "[Audio available]"
            else:
                status = Fore.YELLOW + "[No audio file]"

            print(
                Fore.WHITE
                + f"{index}. {song.title} - {song.artist} "
                  f"{status}"
            )

        try:
            song_number = int(
                input("\nEnter the song number to play: ")
            )

            if song_number < 1 or song_number > len(playlist.songs):
                print(Fore.RED + "Invalid song number.")
                return

        except ValueError:
            print(Fore.RED + "Please enter a valid number.")
            return

        selected_song = playlist.songs[song_number - 1]

        if not selected_song.has_audio_file():
            print(
                Fore.RED
                + "No playable audio file is attached to this song."
            )
            return

        if not self.audio_player.play(selected_song.get_audio_file_path()):
            return

        while True:

            print(Fore.CYAN + "\n========== PLAYER CONTROLS ==========")
            print(Fore.WHITE + "1. Pause")
            print(Fore.WHITE + "2. Resume")
            print(Fore.WHITE + "3. Stop")
            print(Fore.WHITE + "4. Return to main menu")

            choice = input("Select an option: ").strip()

            if choice == "1":

                if self.audio_player.pause():
                    print(Fore.GREEN + "Music paused.")
                else:
                    print(Fore.YELLOW + "Music is not currently playing.")

            elif choice == "2":

                if self.audio_player.resume():
                    print(Fore.GREEN + "Music resumed.")
                else:
                    print(Fore.YELLOW + "Unable to resume playback.")

            elif choice == "3":

                self.audio_player.stop()
                print(Fore.GREEN + "Music stopped.")
                return

            elif choice == "4":

                self.audio_player.stop()
                print(Fore.YELLOW + "Returning to main menu.")
                return

            else:
                print(Fore.RED + "Invalid option. Select 1-4.")

    def run(self):
        """Start and manage the main application."""

        self.display_welcome()

        if not self.login_screen():
            print(Fore.RED + "Access denied. Application closing.")
            self.audio_player.shutdown()
            return

        print(
            Fore.GREEN
            + f"\nWelcome, {self.authenticator.VALID_USERNAME}!"
        )

        try:
            while True:

                choice = self.display_menu()

                if choice == "1":
                    self.view_playlists()

                elif choice == "2":
                    self.create_playlist()

                elif choice == "3":
                    self.add_song()

                elif choice == "4":
                    self.edit_song_details()

                elif choice == "5":
                    self.rename_playlist()

                elif choice == "6":
                    self.delete_playlist()

                elif choice == "7":
                    self.remove_song()

                elif choice == "8":
                    self.identify_duplicates()

                elif choice == "9":
                    self.sort_playlists()

                elif choice == "10":
                    self.sort_songs()

                elif choice == "11":
                    self.shuffle_songs()

                elif choice == "12":
                    self.import_playlists()

                elif choice == "13":
                    self.export_playlists()

                elif choice == "14":
                    self.play_music()

                elif choice == "15":
                    print(Fore.GREEN + "\nThank you for using Music Playlist Sorter.")
                    print(Fore.CYAN + "Application closing...")
                    break

                else:
                    print(
                        Fore.RED
                        + "Invalid selection. Please choose between 1 and 15."
                    )

        except KeyboardInterrupt:
            print(Fore.YELLOW + "\nApplication interrupted.")

        finally:
            self.audio_player.shutdown()


if __name__ == "__main__":
    application = MusicPlaylistApp()
    application.run()
