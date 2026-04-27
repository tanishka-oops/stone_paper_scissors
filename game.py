import random

def stone_paper_scissors(user):
    choices = ["stone", "paper", "scissors"]
    comp = random.choice(choices)

    if user == comp:
        return "Draw"
    elif (user == "stone" and comp == "scissors") or (user == "paper" and comp == "stone") or (user == "scissors" and comp == "paper"):
        return "You Win"
    else:
        return "Computer Wins"

'''print(stone_paper_scissors("stone"))
'''
