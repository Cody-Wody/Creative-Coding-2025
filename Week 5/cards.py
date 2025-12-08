import random

types = [(0,10), "king", "jack", "queen"]
r = random.choice(types)
suits = ["spades", "hearts", "diamonds", "clubs"]
s = random.choice(suits)

print(f"You got a {r} of {s}!")