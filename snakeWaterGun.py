#first game logic 

import random

computer=random.choice([-1,0,1])
gameDic={-1:"snake",0:"water",1:"gun"}
player1=int(input("player1 choice is : "))
print("choice of computer is ",computer)

if computer==player1:
    print("Game Draw")
else:
    if computer==-1 and player1==0:
        print("player1 wins!")
    elif computer==-1 and player1==1:
        print("computer wins!")
    elif computer==0 and player1==1:
        print("computer wins!")
    elif computer==0 and player1==-1:
        print("player1 wins!")
    elif computer==1 and player1==-1:
        print("player1 wins!")
    elif computer==1 and player1==0:
        print("player1 wins!")
    else:
        print("not a valid input!")
