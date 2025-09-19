import random
name= input("enter your name ")
print("hello",name)
print("lets play a game .The number is between 20 - 50 ")
number=random.randint(20, 50)
if number%2==0:
   print("the number is even")
else:
    print("the number is odd")
while True:
    guess=int(input("enter your guess"))
    if guess <number:
        print("your guess is too low")
    elif guess>number:
        print("your guess is too high")
    elif guess==number:
        print("your guess is correct")
        break
