import os, time
import random
from playsound3 import playsound
from threading import Thread, Timer, Event


# storage for audio clips
quakerVid1 = []

# ----------------------------- Main ----------------------------- #

## figure out how to stop all audio manually

## setting - if a loud noise is detected, stop automatically

def main():
    ##### initialize sounds in lists here
    import_sounds("Audio/Quaker Sounds/Vid 1", quakerVid1)

    main_menu()


    ##### do more stuff

#----------------------------- Menu Functions -----------------------------#
def main_menu():
    print("---------------------- Main Menu ----------------------")
    print("1: play random bird sounds")
    print("2: not implemented yet but will play a podcast")

    match(int(input("make a selection for dacdac: "))):
        case 1:
            menu_random_bird_sounds()
        case 2:
            print("uh oh. this is either gonna take 10 hours or however long it'll take you to press ctrl+c")
            menu_play_podcast()
        case _:
            print("you're done")
    main_menu()

def menu_random_bird_sounds():
    inputTime = int(input("how long would you like to play random bird sounds for? (seconds): "))
    play_random_bird_sounds(quakerVid1, inputTime)

def menu_play_podcast():
    playsound("https://www.youtube.com/watch?v=91wX0NRjJqg")

# ----------------------------- Methods ----------------------------- #
def play_random_bird_sounds(inputList: str, seconds: int) -> None:
    event = Event() #<-- event synchronizer

    timer = Timer(seconds, StopCurrentSound, args=(event,))
    birdSounds = Thread(target = PlayBirdSounds, args=(inputList, event,))
    timer.start()
    birdSounds.start()
    timer.join()
    birdSounds.join()

    # stop once a timer runs out.
    print("done")

# ----------------------------- Toolbox ----------------------------- #

def import_sounds (filePath: str, inputList: list) -> None:
    for entry in os.scandir(filePath):
        if entry.is_file():  # check if it's a file
            inputList.append(entry)

def PlayBirdSounds(inputList: list, event: Event) -> None:
    global currentSound
    while(not event.is_set()):
        currentSound = inputList[random.randint(0, len(inputList) - 1)]
        print(currentSound)
        playsound(currentSound)
        time.sleep(random.randint(1, 5))

def StopCurrentSound(event: Event) -> None:
    event.set()


# ----------------------------- Run Main ----------------------------- #

if __name__ == "__main__":
    main()