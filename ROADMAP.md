##  Project Roadmap Checklist: Rock, Paper, Scissors

This roadmap outlines the logical steps taken to build the completed Python Rock, Paper, Scissors game, organized into clear phases.

---

### Phase 1: Foundation & Setup 

| Step | Task Description | Status |
| :--- | :--- | :--- |
| **1.1** | Define the Project Scope and Goals (Simple command-line game). |  Done |
| **1.2** | Set up the Python environment and create the primary script file. |  Done |
| **1.3** | Import the necessary `random` module for computer moves. |  Done |
| **1.4** | Define the global `CHOICES` list (`['rock', 'paper', 'scissors']`). |  Done |

---

### Phase 2: Core Functions Development 

| Step | Task Description | Status |
| :--- | :--- | :--- |
| **2.1** | **Computer Move:** Create `get_computer_move()` to return a random choice. | Done |
| **2.2** | **User Input:** Create `get_user_move()` function. |  Done |
| **2.3** | **Input Validation:** Implement a loop in `get_user_move()` to check if the input is a valid choice. |  Done |
| **2.4** | **Standardization:** Ensure input is handled case-insensitively (using `.lower()`). | Done |
| **2.5** | **Winning Logic:** Create `determine_winner(user, computer)`. |  Done |
| **2.6** | **Tie Condition:** Implement the check for a tie. |  Done |
| **2.7** | **Winning Conditions:** Implement the logic for all three winning scenarios for the user. |  Done |

---

### Phase 3: Game Flow & Presentation

| Step | Task Description | Status |
| :--- | :--- | :--- |
| **3.1** | **Result Display:** Create `display_results()` to print the choices and the final outcome message. |  Done |
| **3.2** | **Single Round:** Create `play_game()` to call the core functions in order (Get User, Get Computer, Determine Winner, Display Results). | Done |
| **3.3** | **Main Function:** Create the `main()` entry point for the application. | Done |
| **3.4** | **Welcome Message:** Add a friendly greeting to the start of the `main()` function. |  Done |
| **3.5** | **Looping Game:** Implement the `while True` loop in `main()` to allow continuous play. |  Done |
| **3.6** | **Play Again Prompt:** Add the prompt at the end of the loop to ask the user if they want to continue. |  Done |
| **3.7** | **Exit Condition:** Implement the logic to `break` the loop and print a farewell message. |  Done |

---

### Phase 4: Finalization & Quality Assurance 

| Step | Task Description | Status |
| :--- | :--- | :--- |
| **4.1** | Add descriptive docstrings to all functions. |  Done |
| **4.2** | Include the standard `if __name__ == "__main__":` block. |  Done |
| **4.3** | **Testing:** Test all possible move combinations (9 total) to ensure the winner determination is flawless. |  Done |
| **4.4** | **Error Testing:** Test with invalid inputs (e.g., 'stone', 'Paper ') to confirm validation works. |  Done |

