import random

def get_choices():
    player_choice = input("Enter a choice (rock, paper, scissors): ").lower()
    options = ['rock', 'paper', 'scissors']
    computer_choice = random.choice(options)
    choices = {"player": player_choice, "computer": computer_choice}
    return choices

def check_win(player, computer):
    print(f"You chose {player}, computer chose {computer}")

    if player == computer:
        return "It's a tie!"
    elif player == "rock":
        return "You win!" if computer == "scissors" else "You lose!"
    elif player == "paper":
        return "You win!" if computer == "rock" else "You lose!"
    elif player == "scissors":
        return "You win!" if computer == "paper" else "You lose!"
    else:
        return "Invalid choice. Please pick rock, paper, or scissors."

# run the game
choices = get_choices()
result = check_win(choices["player"], choices["computer"])
print(result)
