# Playlist Organizer - Adding and Removing a song, Randomly shuffle, Sorting in alphabetically order and Printing longest title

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
            print("Song is not in the playlist! Try again.")

print("-----------Menu-----------")
print("1. Sorting the playlist\n2. Shuffling the playlist\n3. Longest Title in playlist\n4. Quit")

while True:
    choice = input("Enter any one choice(1-4): ")
    match choice:
        case "1":
            playlist.sort()
            print(
                f"Sorting the playlist in Alphabetically order: {', '.join(playlist)}")

        case "2":
            random.shuffle(playlist)
            print(f"Shuffling the Playlist: {', '.join(playlist)} ")

        case "3":
            # ignoring spaces and punctuations
            print(max(playlist, key=lambda song: sum(
                1 for c in song if c.isalnum())))

# lambda is basically a one line function, f(x)->lambda song
# sum(1 for condition): means that if the condition is true then return 1
# therefore it will iterate ove each alphabet and if its number or alphabet it will return 1 for each and then do sum
        case "4":
            print("Quitting!")
            print("Thank You")
            break

        case "":
            print("Enter a choice number! Try again")
