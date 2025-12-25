import os 
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame


def playMusic(folder,songName):
    file_path = os.path.join(folder,song_name)

    if not os.path.exists(file_path):
        print("File not found")
        return
    
    pygame.mixer.music.load(file_path)
    pygame.mixer.music.play()

    print(f"\n Now Playing : {songName}")
    print("commands : [P] : pause, [R] : resume, [S] : stop")

    while True:

        commad = input(" > ").upper()

        if commad == "P":
            pygame.mixer.music.pause()
            print("paused")
        elif commad == "R":
            pygame.mixer.music.unpause()
            print("resumed")
        elif commad == "S":
            pygame.mixer.music.stop()
            print("Stopped")
            return
        else:
            print("Invalied Command")

            

def main():

    try:
        pygame.mixer.init()
    except pygame.err as e:
        print("Audio initialization failed")
        return

    folder= "music"

    if not os.path.isdir(folder):
        print(f"folder '{folder}' not found")
        return


    mp3_files = [file for file in os.listdir(folder) if file.endswith(".mp3")]

    if not mp3_files:

        print("no mp3 files found")

    while True:
        print("***** MP3 PLAYER *****")
        print("My song list")

        for index,song in enumerate(mp3_files, start=1):
            print(f"{index}.{song}")
        
        choic_input = input("Enter the no. of song you want to play (or q|'q' to quit): ")
        
        if choic_input.upper() == 'Q':
            break

        if not choic_input.isdigit():
            print("Enter a valid number ")
        continue

        choice = int(choic_input) - 1

        if 0 <= choice < len(mp3_files):
            playMusic(folder,mp3_files[choice])
        else:
            print("Invalid choice")

if __name__ == "__main__":

        main()