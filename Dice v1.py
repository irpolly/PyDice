# -*- coding: utf-8 -*-
"""
Created on Sun Oct 12 18:03:07 2025

@author: Paul van Heerden
"""
import random
import dice_art
from dice_art import DICE_ART as aascii

def main():
    while True:
        # Generate a random roll between 1 and 6
        roll = random.randint(1, 6)
        
        # Display
        print(f"you rolled a {roll}!\n")
        print(aascii[roll],"\n")
        
        # Ask to roll again
        again = input("Roll again? y/n: ").strip().lower()
        if again != 'y':
            print("Thanks for playing.")
            break
        
if __name__ == "__main__":
    main()
