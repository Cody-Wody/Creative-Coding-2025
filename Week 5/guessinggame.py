import random

r = random.randrange(0,10)
val = -1
while val != r:
    print("Guess the number that I am thinking of:")
    val = int(input())

    if val == r:
      print("Ding ding ding! Correct!")

    elif val > r:
       print("Too high!")
    else:
      print("Too low!")