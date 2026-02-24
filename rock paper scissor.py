"""
i am trying to make a game Rock,Paper, Scissor

"""


import random
list= ["Rock","Paper","Scissor"]

user_move = input("enter your move = Rock,Paper, Scissor: ")
com_move = random.choice(list)

print(f"your move = {user_move}, com_move = {com_move}")

if (user_move==com_move):
    print("Match Tie")
elif user_move == "Rock":
    if (com_move=="Paper"):
        print("paper cover rock , computer win")
    else:
        print("rock brock scissor, you win ")
elif user_move == "Scissor":
    if (com_move =="Rock"):
        print("rock broke scissor,computer win")
    else:
        print('scissor cut paper, you win')
    

