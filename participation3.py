"""
Roll Die
Daniel Shiloh
Roll an n-sided die m times
June 25, 2026
"""

import random

class Die:

    def __init__(self, sides=6):
        """Represents a die with [sides] sides, default 6"""
        self.sides = sides
    
    def roll_die(self):
        """Prints a random number, 1 to [sides]"""
        result = random.randint(1, self.sides)
        print(result)

d6 = Die(sides=6)
for roll in range(10):
    d6.roll_die()

d10 = Die(sides=10)
for roll in range(10):
    d10.roll_die()

d20 = Die(sides=20)
for roll in range(10):
    d20.roll_die()