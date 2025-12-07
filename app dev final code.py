#!/usr/bin/env python3
"""
Rock, Paper, Scissors Game
A simple command-line implementation where the user plays against the computer.
"""

import random

# Step 1: Define the Options
CHOICES = ['rock', 'paper', 'scissors']

def get_computer_move():
    """Step 2: Get the Computer's Move
   
    Returns a random choice from the valid options.
    """
    return random.choice(CHOICES)


def get_user_move():
    """Step 3: Get the User's Move
   
    Prompts the user and validates their input.
    Returns a lowercase, validated choice.
    """
    while True:
        user_input = input("Enter your move (rock, paper, or scissors): ").lower().strip()
        if user_input in CHOICES:
            return user_input
        else:
            print(f"Invalid choice '{user_input}'. Please enter 'rock', 'paper', or 'scissors'.")


def determine_winner(user_move, computer_move):
    """Step 4: Determine the Winner
   
    Compares user and computer moves to determine the outcome.
    Returns: 'tie', 'user_wins', or 'computer_wins'
    """
    # Check for a Tie
    if user_move == computer_move:
        return 'tie'
   
    # Check for a Win (User perspective)
    if (user_move == 'rock' and computer_move == 'scissors') or \
       (user_move == 'paper' and computer_move == 'rock') or \
       (user_move == 'scissors' and computer_move == 'paper'):
        return 'user_wins'
   
    # Otherwise (Catch-All): Computer wins
    else:
        return 'computer_wins'


def display_results(user_move, computer_move, outcome):
    """Step 5: Display the Results
   
    Prints the choices and the outcome in a user-friendly format.
    """
    print("\n" + "=" * 40)
    print(f"Your choice:     {user_move.capitalize()}")
    print(f"Computer choice: {computer_move.capitalize()}")
    print("=" * 40)
   
    if outcome == 'tie':
        print("Result: It's a Tie! ðŸ¤")
    elif outcome == 'user_wins':
        print("Result: You Win! ðŸŽ‰")
    else:  # computer_wins
        print("Result: Computer Wins! ðŸ¤–")
    print("=" * 40 + "\n")


def play_game():
    """Main game loop - play a single round."""
    user_move = get_user_move()
    computer_move = get_computer_move()
    outcome = determine_winner(user_move, computer_move)
    display_results(user_move, computer_move, outcome)


def main():
    """Main entry point - allows playing multiple rounds."""
    print("\nðŸŽ® Welcome to Rock, Paper, Scissors! ðŸŽ®\n")
   
    while True:
        play_game()
       
        play_again = input("Play again? (yes/no): ").lower().strip()
        if play_again not in ['yes', 'y']:
            print("Thanks for playing! Goodbye! ðŸ‘‹\n")
            break


if __name__ == "__main__":
    main()
    