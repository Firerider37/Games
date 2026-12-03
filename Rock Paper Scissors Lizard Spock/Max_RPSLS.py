#cat
'''
Coder:
    Max Epstein
Title:
    RPSLS
Date:
    12/02/2026
Description:
    Rock Paper Scissors Lizard Spock
    - but it works in the same way that using a terminal does
Bugs:
    None
'''

#imports questionary, random, and LMstudio
import questionary #type: ignore
from questionary import Choice, Style #type: ignore
import random
import lmstudio as lms #type: ignore

#List of options for the game
options = ['Rock', 'Paper', 'Scissors', 'Lizard', 'Spock']

#Local AI model for the game
model = lms.llm("qwen2.5-coder-7b-instruct")

#Style for the selector
style = Style([
    ("pointer", "fg:#5c8dff bold"),
    ("highlighted", "fg:#5c8dff bold"),
])

#ASCII Art

rock_txt = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

'''

paper_txt = '''
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
'''

scissors_txt = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

lizard_txt = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

spock_txt = '''
      _    _

     | |  | |
    _| |  | |_

   | | |  | | |
---'   \\  /   )

       |  |  /
       |    /
---.___|___/
'''

art = {'Rock':rock_txt, 'Paper':paper_txt, 'Scissors':scissors_txt,
'Lizard':lizard_txt, 'Spock':spock_txt}


#Game varibles
game_count = 0
game_points = 0
Running = True
prevous_player_responces = []

#defines robot choice for first round
bot = random.choice(options)

#Defines possible winning combinations & the messages that go with them. 
#List order is important because it corresponds to the play list
message = [
    "Paper covers Rock","Rock smashes Scissors","Rock crushes Lizard",
    "Spock vaporizes Rock","Scissors cuts Paper","Lizard eats Paper",
    "Paper disproves Spock","Lizard poisons Spock",
    "Scissors decapitates Lizard","Spock smashes Scissors"]

#Defines all of the possible combinations of plays that can be made in the
#game, and the order of the list is important because it corresponds to the 
#message list
play = [["Paper", "Rock"],["Rock", "Scissors"],["Rock","Lizard"],
        ["Spock", "Rock"],["Scissors", "Paper"],["Lizard", "Paper"],
        ["Paper", "Spock"], ["Lizard", "Spock"],["Scissors", "Lizard"],
        ["Spock", "Scissors"]]



def get_winner(player, bot):
    '''
    Determines the winner of a round of Rock Paper Scissors Lizard Spock.
    Args:
        player (str): The player's choice.
        bot (str): The bot's choice.
    Return/Print:
        Winner Message (str): The message indicating the winner of the round.
    Raises:
        None
    Odd Notes:
        The function uses the global variable game_points to keep track of the
        player's score. Including the global variable game_points in the
        function allows it to be updated when the player wins a round, as this
        is where the winner is determined
    '''
    plays = [player, bot]
    if player == bot:
        return "Draw"
    elif plays in play:
        global game_points
        game_points += 1
        return message[play.index(plays)]
    else:
        return message[play.index(plays[::-1])]


while Running:
    pass
    #Clears screan
    print("\033[H\033[J", end="") 
    #Print top opening
    print("Welcome to Rock, Paper, Scissors, Lizard, Spock")

    #selector panel
    selected = questionary.select(
        "What would you like to play:",
        choices=options,
        pointer=">",
        qmark="",
        style=style,
    ).ask()

    #adds prevous choice to a list
    prevous_player_responces.append (selected)

    #if there has been more than one game, then the bot will be based on an ai
    #model that has acess to prevous responces
    if game_count >= 1:
        bot = model.respond(
            f'''Here are all the prevous responces in a game of Rock Paper Si-
            scors Lizard Spock. {prevous_player_responces}
            Choose an option from the list: {options}
            Make sure to only choose options from that list.
            Your goal is to win and outsmart the other person.
            Respond with nothing but your choice.
            A sample responce would be: Rock ''',
        ).parsed

    #displays what you and the bot choose
    print(f"You chose {selected} and the bot chose {bot}")
    print(art[selected] + "\n" + art[bot])

    #determines the winner and prints the message
    print(get_winner(selected, bot))

    #increases games played by one
    game_count += 1

    #prints how many games you have won and total games
    print(f"You have won {game_points} points out of {game_count} games.")

    #asks if you want to play again, and if it isn't yes stop the running loop
    if not questionary.confirm("Play again?").ask():
        Running = False

#Clears screan
print("\033[H\033[J", end="") 
print("Thanks for playing!")
questionary.press_any_key_to_continue().ask()