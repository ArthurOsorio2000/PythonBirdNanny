import os, time, threading
from playsound3 import playsound

# storage for audio clips
quakerVid1 = []

# faux inputs to be replaced by user input
lengthOfQuakerSounds = 15

def main():
    ##### initialize sounds in lists here
    ImportSounds("Audio/Quaker Sounds/Vid 1", quakerVid1)

    # play all sounds in list
    for sound in quakerVid1:
        print(f"Playing: {sound.name}")
        playsound(sound)
    
    #call this?
    ##### do more stuff

def ImportSounds (filePath, inputList):
    for entry in os.scandir(filePath):
        if entry.is_file():  # check if it's a file
            inputList.append(entry)
    pass

playSounds = False
# wait random intervals to play random sounds. repeat this for a number of minutes? 
# globally,generate a list of all possible sounds
def PlayRandomBirdSounds(inputList, seconds):
    TogglePlaySounds(True)
    timer = threading.Timer(seconds, TogglePlaySounds, args=(False,))
    currentSound = None

    # with the list of random bird sounds, select one to play randomly,
    # inputList[random number]
    # then wait randomly, percentage based logarithmically from between 0.5 and 5-10 seconds?
    # time.sleep(random time)
    # stop once a timer runs out.
    timer.start()
    timer.join()
    print("done")
    if timer <= 0:
        currentSound.stop()
    
    # could any of these help?
    time.sleep(timer)

def TogglePlaySounds(input):
    global playSounds
    playSounds = input

#run main
if __name__ == "__main__":
    main()