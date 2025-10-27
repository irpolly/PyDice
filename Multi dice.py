# -*- coding: utf-8 -*-
"""
Created on Sun Oct 12 22:15:17 2025

@author: Paul van Heerden
"""
import random
from dice_art import DICE_ART as aascii

# Ask user for number of dice to roll with validation
def get_num_dice():
    while True:
        try:
            num = input("How many dice do you wish to roll?\n")
            num = float(num)  # Using float to catch decimals
            if num != int(num):  # Check for decimal input
                print("\nNo can do!: \nHow do you expect me to roll only part of a dice?!?\nPlease enter a whole number, not a decimal.\n")
            elif num < 1:  # Check for minimum number of dice
                print("\nThrowing a negative or zero dice is like not throwing any dice at all:\nNumber of dice must be at least 1.\n")
            elif num == 42:  # Special easter egg case
                print("\nThe answer to life, the universe and everything is not a valid number of dice to roll here.\nPlease choose a number between 1 and 6.\n")
            elif num > 6:  # Check for maximum number of dice
                print("\nSorry Buddy: \nDue to console limitations I cannot display more than 6 dice without things going wonky.\n")  
            else:  # Valid input
                return int(num)
        except ValueError:
            print("\nError: \nThis isn't a conversational AI! Typing text won't work silly.\nPlease enter a whole number between 1 and 6.\n")
        pass  # Continue to main loop

# Roll the dice
def roll_dice(num_dice):
    return [random.randint(1, 6) for _ in range(num_dice)]

# Display the dice rolls with ASCII art
def display_dice(rolls):
    if not rolls:
        return
    print(f"\nYou rolled:\n\n{', '.join(str(r) for r in rolls)}\n")
    
    # Split each die's art into lines
    dice_lines = [aascii[roll].strip().split('\n') for roll in rolls]
    
    # Combine lines horizontally
    for i in range(5):  # Each die has 5 lines
        line = '  '.join(die[i] for die in dice_lines)
        print(line)

# Main program loop
def main():
    while True:
        num_dice = get_num_dice()
        if num_dice is None:
            print("\nThanks for playing!\n")
            break
            
        rolls = roll_dice(num_dice)
        display_dice(rolls)
        
        # Ask to roll again
        again = input("\nRoll again? (y/n): \n").strip().lower()
        if again in ['yes', 'y', 'sure', 'yep', 'yeah', 'of course', 'roll again', 'let\'s go', 'why not', 'do it', 'again', 'one more time', 'another', 'more', 'go']:
            continue
        elif again in ['no', 'n', 'nope', 'nah', 'exit', 'quit', 'stop']:
            print("\nThanks for playing!\n")
            break
        else:
            print("\nInvalid input.\nStop Fooling Around!!!\nExiting the game.\n")
            break

if __name__ == "__main__":
    main()