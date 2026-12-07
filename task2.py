# Playlist Organizer - Adding and Removing a song, Randomly shuffle and Sorting in alphabetically order

import random

playlist = ["Let it go", "Last Chritsmas", "Blinding Lights", "Purple Rain"]
print(f"The Playlist: {', '.join(playlist)}")

while True:
    task = input("Taks: Add or Remove a song or Quit: ").strip().lower()
    if task in ("add a song", "add"):
        add = input("Song name to add: ").strip()
        playlist.append(add)
        print(f"The modified playlist: {', '.join(playlist)} ")
    elif task in ("quit", ""):
        print("Quitting!")
        break
    elif task in ("remove a song", "remove"):
        throw = input("Which song to remove: ").strip().lower()
        for song in playlist:
            if throw == song.lower():
                playlist.remove(song)
                print(f"The Modified Playlist: {', '.join(playlist)}")
                break
        else:
            print("Not in the list")
            break

random.shuffle(playlist)
print(f"Shuffling the Playlist: {', '.join(playlist)} ")

playlist.sort()
print(f"Sorting the playlist in Alphabetically order: {', '.join(playlist)}")
