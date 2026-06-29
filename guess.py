import random

a=random.randint(1,101)
b=int(input("Guess the number : "))

count=0
while(a!=b):
    if(b<a):
        b=int(input("Guess higher then that : "))
    
    if(b>a):
        b=int(input("Guess lower then that : "))

    count=count+1

print("Hurrey you have guess it !")
f=open("yourScore.txt","a")
f.write(f"your score = {count}\n")
f.close()