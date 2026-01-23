import os, time
import random
from playsound3 import playsound
from threading import *

thread_running = True
# storage for audio clips
quakerVid1 = []

class CurrentAudio:
    def __init__(self):
        self.sound = None
        self.lock = Lock()


    def setsound(self, sound):
        self.sound = sound

    def getsound(self):
        return self.sound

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
    playsound("https://www.youtube.com/watch?v=91wX0NRjJqg") #doesn't work

# ----------------------------- Methods ----------------------------- #
def play_random_bird_sounds(inputList: str, seconds: int) -> None:
    event = Event() #<-- event synchronizer
    global thread_running
    current_sound = CurrentAudio()

    thread_running = True

    ###############----------------this works for some reason-----------------#####################
    # chosen_audio = inputList[random.randint(0, len(inputList) - 1)]
    # print(chosen_audio)
    # #you need to push to sound out of the thread somehow - or instantiate it before the thread
    # current_sound = playsound(chosen_audio)
    ###############-----------------------------------------------------------#####################
    ##would it have anything to do with threading? even if I created the bird sounds thread prior
    ## to the other two, it would still be on the same thread and the global variable wouldn't be
    #affected until after all threads are closed?

    timer = Timer(seconds, stop_current_sound, args=(event,))
    bird_sounds = Thread(target = bird_sound_player, args=(current_sound, inputList, event,))
    # user_input = Thread(target = take_user_input(current_sound))
    timer.start()
    bird_sounds.start()
    # user_input.start()

    timer.join()

    thread_running = False
    event.set()

    # stop once a timer runs out.
    print("done")

# ----------------------------- Toolbox ----------------------------- #

def import_sounds (filePath: str, inputList: list) -> None:
    for entry in os.scandir(filePath):
        if entry.is_file():
            inputList.append(entry)


current_sound = None

# I realise now that to make these methods work and share data among a class
# they all need to be inside the class.

# I'm going to bed

def bird_sound_player(self, inputList: list, event: Event) -> None:
    global current_sound
    global thread_running
    while(thread_running and not event.is_set()):
        chosen_audio = inputList[random.randint(0, len(inputList) - 1)]
        print(chosen_audio)
        #you need to push to sound out of the thread somehow - or instantiate it before the thread
        insertsound = playsound(chosen_audio)
        self.setsound(insertsound)
        wait_time = random.randint(5, 30)
        print(f"waiting for {wait_time} seconds")
        time.sleep(wait_time)

def stop_current_sound(event: Event) -> None:
    # global currentSound
    # currentSound.stop
    event.set()

def take_user_input(self):
    global current_sound
    user_input = input("Type user input: ")

    self.getsound().stop()
    print("the input user is: ", user_input)


# ----------------------------- Run Main ----------------------------- #

if __name__ == "__main__":
    main()