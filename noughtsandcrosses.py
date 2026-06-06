# Student Name: Aayush Khatiwada
# Student Id: 2407726

import random, time # imported time to use sleep() function
import os.path
import json
random.seed()

def draw_board(board:list) -> None:
    '''Displays the list <board> in proper structure for playing game'''
    # draws the board
    for r in board:
        print("-" * 13)
        print("|", end='')   
        for c in r:
            print(f" {c} |", end='')
        print()
    print("-" * 13)


def welcome(board:list) -> None:
    '''Prints the welcome message to the user along with the structure of board'''
    print('Welcome to the "Unbeatable Noughts-and-crosses" game.')
    # displays the board by calling draw_board(board)
    print("The board layout is shown below: ")
    draw_board(board)
    print("When prompted, enter the number corresponding to the square you want.\n")


def initialise_board(board:list)-> list:
    '''Replaces all items of the list <board> with one space " " '''
    # iterates over each item of board and sets it to ' '
    for i in range(len(board)):
        for j in range(len(board[i])):
            board[i][j] = ' '

    return board
    

def get_player_move(board:list) -> (int, int):
    '''Asks the user for the cell to put the X in'''
    row, col = 0, 0
    ok = False

    # takes input until vaid cell is chosen
    while not ok:
        try:
            print(" " * 19, "1 2 3")
            print(" " * 19, "4 5 6")
            choice = int(input("Choose your square: 7 8 9: "))
            if choice not in range(1, 10):
                raise IndexError

            if 1 <= choice <= 3:
                row = 0
                col = choice - 1
            
            elif 4 <= choice <= 6:
                row = 1
                col = choice - 4
            
            elif 7 <= choice <= 9:
                row = 2
                col = choice - 7
            
            if board[row][col] == ' ':
                ok = True
            else:
                print("Square already in use. Invalid choice.")
        except (ValueError, IndexError) as err:
            print("\n","*"*5," Invalid Square ","*"*5,"\n")
        # returns row and col
    return row, col


def choose_computer_move(board: list) -> (int, int):
    '''Determines the input cell for the computer using random module'''
    # lets the computer chose a cell to put a nought in
    row, col = random.choices([0,1,2], k=2)
    while board[row][col] != ' ':
        row, col = random.choices([0,1,2], k=2)

    # returns row and col
    return row, col


def check_for_win(board:list, mark:str) -> bool:
    '''Checks if either the player or the computer has won the game'''
    # check horizontal
    for r in board:
        if r.count(mark) == 3:
            return True
    
    # transpose the board
    board_t = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    # check vertical on the original board
    for i in range(len(board)):
        for j in range(len(board)):
            board_t[j][i] = board[i][j]
    
    for c in board_t:
        if c.count(mark) == 3:
            return True
    
    diag_1 = [board[0][0], board[1][1], board[2][2]]
    diag_2 = [board[0][2], board[1][1], board[2][0]]

    # returns True if someone won, False otherwise
    if diag_1.count(mark) == 3 or diag_2.count(mark) == 3:
        return True
    
    return False


def check_for_draw(board:list) -> bool:
    '''Checks if the game is drawn or nor'''
    # checks if all cells are occupied
    # returns True if it is, False otherwise
    for r in board:
        if r.count(' ') != 0:
            return False
    return True
        

def play_game(board:list) -> int:
    '''Actual code that manages all previously defined functions to play the game.'''

    # calls initialise_board(board) function to set the board cells to all single spaces ' '
    board = initialise_board(board)

    # clear the screen for better experience
    os.system('cls')

    # draws the board
    draw_board(board)

    while True:
        # gets the player move, updates and draws the board
        r, c = get_player_move(board)
        board[r][c] = 'X'
        os.system('cls') # clears the screen
        draw_board(board)
        
        # checks if the player has won by calling check_for_win(board, mark),
        state = check_for_win(board, 'X')
        if(state):
            print('You won!')
            # if so, returns 1 for the score
            return 1

        # if not checks for a draw by calling check_for_draw(board)
        state = check_for_draw(board)
        if (state):
            print('!!Draw!!')
            # if drawn, returns 0 for the score
            return 0

        # pretends like computer is thinking
        print("Computer thinking...")
        time.sleep(2) # waits 2sec before executing remaining code

        # calls choose_computer_move(board) to choose a move for the computer
        r, c = choose_computer_move(board)

        # updates and draws the board
        board[r][c] = 'O'
        os.system('cls') # clears the screen
        draw_board(board)

        # checks if the computer has won by calling check_for_win(board, mark),
        state = check_for_win(board, 'O')
        if state:
            print('You lost!')
            # if so, returns -1 for the score
            return -1

        # if not checks for a draw by calling check_for_draw(board)
        state = check_for_draw(board)
        if (state):
            print("It's a draw!")
            # if so, returns 0 for the score
            return 0
                    
                
def menu() -> str:
    '''Displays menu to the user and return their choice'''
    # get user input of either '1', '2', '3' or 'q'
    print("1. Play the game\n2. Save the score in file 'leaderboard.txt'\n3. Load and display the score from 'leaderboard.txt'\nq. Quit the game")
    choice = input("Make your choice: ")

    while choice not in ['q', '1', '2', '3', '4']:
        choice = input("Invalid choice. Make your choice: ")
    return choice


def load_scores() -> dict:
    '''Loads the leaderboard scores from "leaderboard.txt" '''
    leaders = {}
    # open the file and read contents
    with open('leaderboard.txt', 'r') as scores:
        dump = scores.read()
        if dump != '':
            leaders = json.loads(dump)

    # returns the scores in a Python dictionary leaders
    return leaders
    
    
def save_score(score:int) -> None:
    '''Save the player's score along with their name in a key value pair.'''
    # displays current score
    current_scores = load_scores()
    print(current_scores)

    # asks the player for their name
    name = input("Enter your name: ")
    current_scores[name] = score
    # saves the current score to the file 'leaderboard.txt'
    with open('leaderboard.txt', 'w') as scores:
        scores.write(json.dumps(current_scores))


def display_leaderboard(leaders:dict) -> None:
    '''Displays the leaderboard scores'''
    # prints the scores along with name
    print("Current Leaderboards: ")
    print("-"*41)
    print('|\tName\t\t|\tScore\t|')
    print('-'*41)
    for n in leaders:
        print(f'|\t{n}\t\t|\t{leaders[n]}\t|')
    
    print("-"*41)