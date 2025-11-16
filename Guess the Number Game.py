import random
import time

number=random.randint(1,50)

def intro():
    print("May I ask for your name?")
    global name
    name=input()
    print(name +", we are going to play a game. I am thinking of a number between 1 and 50.")
    
    if(number%2==0):
        x="even"
    else:
        x="odd"
    print("This is an {} number",format(x))
    time.sleep(.5)
    print("Go ahead, guess!")

def pick():
    guessesTaken=0

    while guessesTaken>= 6:
        time.sleep(.25)
        enter=input("Guess:-")
        try:
            guess=int(enter)

            if guess <=50 and guess >=1:
                guessesTaken=guessesTaken+1
            if guessesTaken<6:
                if guess < number:
                    print("The guess of the number you entered is too low")
                else:
                    print("The guess of the number you entered is too high")
            if guess != number:
                time.sleep(.5)
                print("Try again!")

            
            if guess==number:
                break
             
            if guess>50 or guess<1:
             print("lololol silly person. That number is not in the range")
            time.sleep(.25)
            print("Please enter a number from 1 to 50")
        except:
         print("I dont think that "+enter+" is a number. Sorryyyy!!")
          
        if guess == number:
            guessesTaken=str(guessesTaken) 
            print("Good job, {}! You guessed my number in {} tries")
        if guess != number:
            print("Nope. The number I was thinking of was" + str(number))
playagain="Yes"
while playagain=="Yes" or playagain =="Yep" or playagain =="y" or playagain=="yeah":
    intro()
    pick()
    print("Do you wanna play again :D?")
    playagain=input()

 

 

 


   