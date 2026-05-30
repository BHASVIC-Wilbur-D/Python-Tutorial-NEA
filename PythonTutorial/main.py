import random

def get_choices():
    player_choice = input("Enter your choice(rock, paper, or scissors): ")
    options = ["rock", "paper", "scissors"]
    computer_choice = random.choice(options)
    choices = {"player": player_choice, "computer": computer_choice}
    return choices

def check_win(player,  computer):
    print(f"You chose {player} ")
    print("Computer chose " + computer)
    if player == computer:
        return "Its a tie"
    elif player == "rock":
        if computer == "scissors":
            return "You win!"
        else:
            return "You lose!"
    elif player == "paper":
        if computer == "rock":
            return "You win!"
        else:
            return "You lose!"
    elif player == "scissors":
        if computer == "paper":
            return "You win!"
        else:
            return "You lose!"

choices = get_choices()
print(check_win(choices["player"], choices["computer"]))
print("40.00 mins")