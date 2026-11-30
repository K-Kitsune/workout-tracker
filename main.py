from rich import print
import sys

def mainMenu():
    print("***************************************\n"
        "Welcome! Please select an option:\n" 
        "1) Do a workout\n" \
        "2) Add a new workout\n" \
        "3) Stats\n" \
        "4) Exit\n" \
        "***************************************")

def doWorkout():
    print("Do workout loser")


def addWorkout():
    print("add workout nerd")

def stats():
    print("look at stats weirdo")


if __name__ == "__main__":

    print("ts pmo")
    
    while True:
        mainMenu()
        selection = input("")
        
        if selection == "1":
            doWorkout()
        elif selection == "2":
            addWorkout()
        elif selection == "3":
            stats()
        elif selection == "4":
            # option 4 is closing the program ez asf so just do it here
            sys.exit()
        else:
            print("Please enter a valid number.")
