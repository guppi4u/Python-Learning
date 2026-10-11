
"""
Write a program to simulate a game of Rock, Paper, Scissors.
The game will prompt the player to choose rock, paper, or scissors by typing 'r',
'p', or 's'. The computer will randomly select its choice. The game will then display
both choices using emojis and determine the winner based on the rules.

"""

import random
def rock_paper_scissors():
    possible_choice=["Rock","Paper","Scissors"]

    # user input 
    user_choice=input('Rock, Paper,Scissors ?: ')
    # computer selection 
    computer_choice=random.choice(possible_choice)

    # Control enters here a conditional logic 

    # block-1
    if user_choice == computer_choice:
        print(f"Both player selected {user_choice} :It's a tie")

    # block -2
    elif user_choice =='Rock':
        if computer_choice =='Scissors':
            print('Rock smashes Scissors, You win !!!')
        else:
            print('Paper covers Rock, You loose!!!')
    # block-3
    elif user_choice =='Paper':
        if computer_choice =='Rock':
            print('Paper covers Rock, You win!!!')
        else:
            print('Scissors cut Paper, You loose!!!')

    # block -4

    elif user_choice=='Scissors':
        if computer_choice =='Paper':
            print('Scissors cut the Papaer , You win!!!')
        else:
            print('Rock smahes the Scissors , You loose!!!')


        



    



rock_paper_scissors()