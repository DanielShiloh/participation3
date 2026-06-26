"""
Roll Die
Daniel Shiloh
Roll an n-sided die m times
June 25, 2026
"""

import random

class Die:

    def __init__(self, sides):
        """Represents a die with [sides] sides"""
        self.sides = sides
    
    def roll_die(self):
        """Prints a random number, 1 to [sides]"""
        result = random.randint(1, self.sides)
        print(result)

#create n-sided die
my_die = Die(sides=6)

#roll 10 times
for roll in range(10):
    my_die.roll_die()