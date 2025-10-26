# -*- coding: utf-8 -*-
"""
Created on Sun Oct 12 22:15:17 2025

@author: Paul van Heerden
"""
import random
from dice_art import DICE_ART as aascii

def get_num_dice():
    while True:
        try:
            num = input("How many dice do you wish to roll? ")
            num = float(num)  # Use float to catch decimals
            if num != int(num):
                print("Error: Please enter a whole number, not a decimal.")
            elif num < 1:
                print("Error: Number of dice must be at least 1.")
            elif num > 6:
                print("Error: Cannot roll more than 6 dice.")
            else:
                return int(num)
        except ValueError:
            print("Error: This isn't a conversational AI-text won' work.")
        
        # Ask to try again after any error
        again = input("Try again? (y/n): ").strip().lower()
        if again != 'y':
            return None  # Indicates user wants to quit

def roll_dice(num_dice):
    return [random.randint(1, 6) for _ in range(num_dice)]

def display_dice(rolls):
    if not rolls:
        return
    print(f"You rolled: \n{', '.join(str(r) for r in rolls)}\n")
    
    # Split each die's art into lines
    dice_lines = [aascii[roll].strip().split('\n') for roll in rolls]
    
    # Combine lines horizontally
    for i in range(5):  # Each die has 5 lines
        line = '  '.join(die[i] for die in dice_lines)
        print(line)

def main():
    while True:
        num_dice = get_num_dice()
        if num_dice is None:
            print("Thanks for playing!")
            break
            
        rolls = roll_dice(num_dice)
        display_dice(rolls)
        
        # Ask to roll again
        again = input("\nRoll again? (y/n): \n").strip().lower()
        if again != 'y':
            print("\nThanks for playing!\n")
            break

if __name__ == "__main__":
    main()