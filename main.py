import random
computer=random.choice([-1,0,1])
yourchoice=input("enter your choice: ")
yourDict={"s":1, "w":-1,"g":0}
you=yourDict[yourchoice]
if(computer==you):
    print("Draw!!")
elif(computer==1 and you==-1):
    print("Computer wins!!")
elif(you==1 and computer==-1):
    print("You win!!")
elif(computer==-1 and you==0):
    print("Computer Wins!!")
elif(you==-1 and computer==0):
    print("You win!!")
elif(computer==0 and you==1):
    print("Computer Wins!!")
elif(you==0 and computer==1):
    print("you win!!")

else:
    print("invalid inputs")