import random

def roll_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    total = die1 + die2
    print(f"You rolled {die1} + {die2} = {total}")
    return total

def play_craps():
    print("=== Welcome to Craps Game! ===")
    first_roll = roll_dice()
    
    if first_roll in (7, 11):
        print("Congratulations! You rolled 7 or 11. You WIN!")
    elif first_roll in (2, 3, 12):
        print("CRAPS! You rolled 2, 3 or 12. Casino WINS!")
    else:
        goal = first_roll
        print(f"\nYour GOAL number is {goal}. Keep rolling to hit {goal} again!")
        print("If you roll a 7 before your goal, you lose.\n")
        
        while True:
            input("Press Enter to roll the dice again...")
            current_roll = roll_dice()
            
            if current_roll == goal:
                print(f"Awesome! You hit your goal ({goal}) again. You WIN!")
                break
            elif current_roll == 7:
                print("Oh no! You rolled a 7 before reaching your goal. Casino WINS!")
                break

if __name__ == "__main__":
    play_craps()
