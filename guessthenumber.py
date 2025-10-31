import random
import time

number = random.randint(1, 100)

def intro():
    print("May I ask for your name ?")
    global name 
    name = input()
    print(name + ", We are going to play a game, I am thinking of a number between 1 to 100")
    if number%2==0:
        x = 'even'
    else:
        x = 'odd'
    print("\n This is an {} number".format(x))
    time.sleep(.5)
    print("Go ahead, Guess!!")

def pick():
    guessesTaken = 0

    while guessesTaken < 6:
        time.sleep(.25)
        enter = input("Guess: ")

        try:
            guess = int(enter)

            if guess>100 or guess<1:
                guessesTaken=guessesTaken+1
                if guessesTaken<6:
                    if guess<number:
                        print("The guess of the number you have taken is to low")
                    if guess>number:
                        print("The guess of the number you have taken is to high")
                    if guess != number:
                        time.sleep(.5) 
                        print("Try again !") 
                    if guess==number:
                        break
            
            if guess>100 or guess<1:
                print("That number isnt in range")
                time.sleep(.25)
                print("Enter a number between 1 and 100")
        
        except:
            print("I dont thing that"+enter+"is a number")
    
    if guess == number:
        guessesTaken = str(guessesTaken)
        print("good job {}! You guessed my number in {} guesses!".format(name, guessesTaken))
    
    if guess != number:
        print("Nope, The number I was thinking of was" +str(number))

playagain = "yes"
while playagain == "yes" or playagain == "y" or playagain == "yes":
    intro()
    pick()
    print("Do you want to play again")
    playagain = input()