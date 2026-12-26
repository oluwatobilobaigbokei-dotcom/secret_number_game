from random import randint
import json
from pathlib import Path

#location of json file
BASE_DIR=Path(__file__).parent
STATS_FILE= BASE_DIR/'win_or_loss.json'

def secret_code():
    secret = randint(1,10)
    return secret
def guess_code():
    try:
        guess = int(input('Guess the secret code (between 1 and 10): '))
        if guess<1 or guess>10:
            return None
    except ValueError:
        return None
    return guess
def wrong_guess(guess,secret,trails):
    if guess > secret:
        print('TOO HIGH!')
        print('WRONG GUESS! TRY AGAIN!')
        print(f'TRAILS LEFT: {trails}')
    elif guess < secret:
        print('TOO LOW!')
        print('WRONG GUESS! TRY AGAIN!')
        print(f'TRAILS LEFT: {trails}')
def invalid_guess(guess,trails):
    if guess is None:
        print('INVALID INPUT')
        print(f'TRAILS LEFT: {trails}')
        return True
    return False
def correct_guess(guess,secret):
    if guess == secret:
        print('YOU WON!')
        return True
    return False

def main():
    print('==|WELCOME TO THE SECRET CODE GAME!|==')
    trails=2
    correct = False
    secret = secret_code()
    #implementing json(getting win and loss)
    try:
        with open(STATS_FILE,'r') as file:
            content=json.load(file)
        total_wins=content.get('total_wins',0)
        highest_wins=content.get('highest_wins',0)
        total_games=content.get('total_games',0)
        total_loss=content.get('total_loss',0)
        won=content.get('won',0)
        
    except (FileNotFoundError,json.JSONDecodeError):
        total_wins=0
        highest_wins=0
        total_games=0
        total_loss=0
        won=0
    print(f'TOTAL GAMES: {total_games}')
    print(f'HIGHEST WINS: {highest_wins}')
    print(f'TOTAL WINS: {total_wins}')
    print(f'TOTAL LOSS: {total_loss}')
    #loop
    while trails >=0 and not correct:
        guess = guess_code()
        correct= correct_guess(guess,secret)
        if correct:
            won+=1
            total_wins+=1 
            total_games+=1  
        if invalid_guess(guess,trails):
            pass
        else:
            wrong_guess(guess,secret,trails)
        if trails==0 and not correct:
            print(f'YOU LOST!')
            print(f'SECRET NUMBER: {secret}')
            total_games+=1
            total_loss+=1
        trails -= 1
    #updating the streal values
    if correct:
        if highest_wins<won :
            highest_wins=won 
    else:
        won=0   


    #implementing json(saving win and loss)
    tracker={
        'total_games':total_games,
        'highest_wins':highest_wins,
        'total_wins':total_wins,
        'total_loss':total_loss,
        'won': won
    }
    with open(STATS_FILE,'w') as file:
        json.dump(tracker,file,indent=4)
    
        
main()