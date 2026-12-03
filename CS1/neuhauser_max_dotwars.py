""""
┌───────────────────────────────────────────────────────────────────────────┐
│                                 Dot Wars                                  │
├───────────────────────────────────────────────────────────────────────────┤
│ Name: Max Neuhauser                                                       │
| Course: CS2                                                               |
│ Log: 1.0 MN                                                               |
| Bugs: Players can enter blank names and invalid inputs, Ships_remaining   │
│        always assumes there are five ships                                │
│ Description: Numerous functions that replicate a simplified game of       |
|              Battleship                                                   |
└───────────────────────────────────────────────────────────────────────────┘
""" 

def color_text(text, color_name):
    """
    Description:
        Print the given text in a specified color.
    
    Args:
        text (str): The text to be printed.
        color_name (str): The color of the text to be printed.
    """
        
    colors = {                                                                                                 # Dictionary mapping color names to their ANSI escape codes for terminal text coloring
        'black': '\033[30m',                                                                                   # Black text color
        'red': '\033[31m',                                                                                     # Red text color
        'green': '\033[32m',                                                                                   # Green text color
        'yellow': '\033[33m',                                                                                  # Yellow text color
        'blue': '\033[34m',                                                                                    # Blue text color
        'magenta': '\033[35m',                                                                                 # Magenta (purple) text color
        'cyan': '\033[36m',                                                                                    # Cyan text color
        'white': '\033[37m',                                                                                   # White text color
        'reset': '\033[0m',                                                                                    # Reset text color to default
    }
    
    color_code = colors.get(color_name.lower(), '\033[37m')                                                    # Get the ANSI color code for the given color name, defaulting to white if the color is not found
    return f"{color_code}{text}\033[0m"                                                                        # Print the text with the specified color, followed by the reset code to ensure no color leaks

def print_colored_text(text, color): 
    '''
    Description:
        Prints the given text in a specified color

    Args:
        text (str): The text to be printed
        color (str): The color of the text to be printed
    Returns:
        None
    Prints:
        (color_text(text, color)): The given text in the specified color
    '''                                                                                                        # Define colored text
    print(color_text(text, color))    

def input_colored_text(text, color):   
    '''
    Description:
        Prompts the user for input with colored text.
    
    Args:
        text (str): The prompt text to display to the user
        color (str): The color of the prompted text
    Returns:
        input(color_text(text, color)): The user's input as a string
    '''   
    return input(color_text(text, color)) 

def display_board_shoot(board_shoot):
    '''
    Description:
        Displays the 5x5 grid board

    Args:
        board_shoot (list): 5x5 grid containing strings
    Prints:
        Dot Wars board layout
    '''

    print("\n")
    print("     1   2   3   4   5 ")
    print(f" A | {color_text(board_shoot[0][0], 'red') if board_shoot[0][0] == 'X' else color_text(board_shoot[0][0], 'green') if board_shoot[0][0] == 'O' else board_shoot[0][0]} | {color_text(board_shoot[0][1], 'red') if board_shoot[0][1] == 'X' else color_text(board_shoot[0][1], 'green') if board_shoot[0][1] == 'O' else board_shoot[0][1]} | {color_text(board_shoot[0][2], 'red') if board_shoot[0][2] == 'X' else color_text(board_shoot[0][2], 'green') if board_shoot[0][2] == 'O' else board_shoot[0][2]} | {color_text(board_shoot[0][3], 'red') if board_shoot[0][3] == 'X' else color_text(board_shoot[0][3], 'green') if board_shoot[0][3] == 'O' else board_shoot[0][3]} | {color_text(board_shoot[0][4], 'red') if board_shoot[0][4] == 'X' else color_text(board_shoot[0][4], 'green') if board_shoot[0][4] == 'O' else board_shoot[0][4]} |")
    print("   ----+---+---+---+----")
    print(f" B | {color_text(board_shoot[1][0], 'red') if board_shoot[1][0] == 'X' else color_text(board_shoot[1][0], 'green') if board_shoot[1][0] == 'O' else board_shoot[1][0]} | {color_text(board_shoot[1][1], 'red') if board_shoot[1][1] == 'X' else color_text(board_shoot[1][1], 'green') if board_shoot[1][1] == 'O' else board_shoot[1][1]} | {color_text(board_shoot[1][2], 'red') if board_shoot[1][2] == 'X' else color_text(board_shoot[1][2], 'green') if board_shoot[1][2] == 'O' else board_shoot[1][2]} | {color_text(board_shoot[1][3], 'red') if board_shoot[1][3] == 'X' else color_text(board_shoot[1][3], 'green') if board_shoot[1][3] == 'O' else board_shoot[1][3]} | {color_text(board_shoot[1][4], 'red') if board_shoot[1][4] == 'X' else color_text(board_shoot[1][4], 'green') if board_shoot[1][4] == 'O' else board_shoot[1][4]} |")
    print("   ----+---+---+---+----")      
    print(f" C | {color_text(board_shoot[2][0], 'red') if board_shoot[2][0] == 'X' else color_text(board_shoot[2][0], 'green') if board_shoot[2][0] == 'O' else board_shoot[2][0]} | {color_text(board_shoot[2][1], 'red') if board_shoot[2][1] == 'X' else color_text(board_shoot[2][1], 'green') if board_shoot[2][1] == 'O' else board_shoot[2][1]} | {color_text(board_shoot[2][2], 'red') if board_shoot[2][2] == 'X' else color_text(board_shoot[2][2], 'green') if board_shoot[2][2] == 'O' else board_shoot[2][2]} | {color_text(board_shoot[2][3], 'red') if board_shoot[2][3] == 'X' else color_text(board_shoot[2][3], 'green') if board_shoot[2][3] == 'O' else board_shoot[2][3]} | {color_text(board_shoot[2][4], 'red') if board_shoot[2][4] == 'X' else color_text(board_shoot[2][4], 'green') if board_shoot[2][4] == 'O' else board_shoot[2][4]} |")
    print("   ----+---+---+---+----")
    print(f" D | {color_text(board_shoot[3][0], 'red') if board_shoot[3][0] == 'X' else color_text(board_shoot[3][0], 'green') if board_shoot[3][0] == 'O' else board_shoot[3][0]} | {color_text(board_shoot[3][1], 'red') if board_shoot[3][1] == 'X' else color_text(board_shoot[3][1], 'green') if board_shoot[3][1] == 'O' else board_shoot[3][1]} | {color_text(board_shoot[3][2], 'red') if board_shoot[3][2] == 'X' else color_text(board_shoot[3][2], 'green') if board_shoot[3][2] == 'O' else board_shoot[3][2]} | {color_text(board_shoot[3][3], 'red') if board_shoot[3][3] == 'X' else color_text(board_shoot[3][3], 'green') if board_shoot[3][3] == 'O' else board_shoot[3][3]} | {color_text(board_shoot[3][4], 'red') if board_shoot[3][4] == 'X' else color_text(board_shoot[3][4], 'green') if board_shoot[3][4] == 'O' else board_shoot[3][4]} |")
    print("   ----+---+---+---+----")
    print(f" E | {color_text(board_shoot[4][0], 'red') if board_shoot[4][0] == 'X' else color_text(board_shoot[4][0], 'green') if board_shoot[4][0] == 'O' else board_shoot[4][0]} | {color_text(board_shoot[4][1], 'red') if board_shoot[4][1] == 'X' else color_text(board_shoot[4][1], 'green') if board_shoot[4][1] == 'O' else board_shoot[4][1]} | {color_text(board_shoot[4][2], 'red') if board_shoot[4][2] == 'X' else color_text(board_shoot[4][2], 'green') if board_shoot[4][2] == 'O' else board_shoot[4][2]} | {color_text(board_shoot[4][3], 'red') if board_shoot[4][3] == 'X' else color_text(board_shoot[4][3], 'green') if board_shoot[4][3] == 'O' else board_shoot[4][3]} | {color_text(board_shoot[4][4], 'red') if board_shoot[4][4] == 'X' else color_text(board_shoot[4][4], 'green') if board_shoot[4][4] == 'O' else board_shoot[4][4]} |")

def display_board_choose(board_choose):
    '''
    Description:
        Displays the 5x5 grid board
    
    Args:
        board_choose (list): 5x5 grid containing strings
    Prints:
        Dot Wars board layout
    '''
    
    print("\n")
    print("     1   2   3   4   5 ")
    print(f" A | {board_choose[0][0]} | {board_choose[0][1]} | {board_choose[0][2]} | {board_choose[0][3]} | {board_choose[0][4]} |")
    print("   ----+---+---+---+----")
    print(f" B | {board_choose[1][0]} | {board_choose[1][1]} | {board_choose[1][2]} | {board_choose[1][3]} | {board_choose[1][4]} |")
    print("   ----+---+---+---+----")      
    print(f" C | {board_choose[2][0]} | {board_choose[2][1]} | {board_choose[2][2]} | {board_choose[2][3]} | {board_choose[2][4]} |")
    print("   ----+---+---+---+----")
    print(f" D | {board_choose[3][0]} | {board_choose[3][1]} | {board_choose[3][2]} | {board_choose[3][3]} | {board_choose[3][4]} |")
    print("   ----+---+---+---+----")
    print(f" E | {board_choose[4][0]} | {board_choose[4][1]} | {board_choose[4][2]} | {board_choose[4][3]} | {board_choose[4][4]} |")

def is_valid_cell(board_shoot, row, column):
    '''
    Description:
        Checks if the cell is valid (not already taken) for the player to choose
    
    Args:
        board_shoot (list): 5x5 grid containing strings
        row (int): The row index of the cell to check
        column (int): The column index of the cell to check
    Returns:
        bool: True if the cell is valid (not already taken), False otherwise
    '''
    if board_shoot[row][column] == "-":                                 
        return True
    else:
        return False

def place_ships(board_choose, player):
    '''
    Description:
        Gets the designated player to place their ship position on the board 

    Args:
        board_choose (list): 5x5 grid containing strings                                    
        player (str): The current player (1 or 2) who is making a move
    Return:
        board_choose (list): Updated board with the players chosen move
    '''
    count = 0
    while count < 5:                                                                                           # Loops until the player has placed all five ships. Begins at zero and does not include the number 5
        try:
            display_board_choose(board_choose)
            choice = input(f"It is now {player}'s turn, please enter your five desired ship placement (e.g. A1, B3, C5, etc.): ").lower()
            if choice == "a1": 
                row, column = 0, 0
            elif choice == "a2":
                row, column = 0, 1
            elif choice == "a3":
                row, column = 0, 2
            elif choice == "a4":
                row, column = 0, 3
            elif choice == "a5":
                row, column = 0, 4
            elif choice == "b1":
                row, column = 1, 0
            elif choice == "b2":
                row, column = 1, 1
            elif choice == "b3":
                row, column = 1, 2
            elif choice == "b4":
                row, column = 1, 3
            elif choice == "b5":
                row, column = 1, 4
            elif choice == "c1":
                row, column = 2, 0
            elif choice == "c2":
                row, column = 2, 1
            elif choice == "c3":
                row, column = 2, 2
            elif choice == "c4": 
                row, column = 2, 3
            elif choice == "c5": 
                row, column = 2, 4
            elif choice == "d1":
                row, column = 3, 0
            elif choice == "d2":
                row, column = 3, 1
            elif choice == "d3":
                row, column = 3, 2
            elif choice == "d4":
                row, column = 3, 3
            elif choice == "d5":
                row, column = 3, 4
            elif choice == "e1": 
                row, column = 4, 0
            elif choice == "e2":
                row, column = 4, 1
            elif choice == "e3":
                row, column = 4, 2
            elif choice == "e4":
                row, column = 4, 3
            elif choice == "e5":
                row, column = 4, 4
            else:
                print("invalid input. Please enter a valid input (e.g. A1, B3, C5, etc.)")
                continue

            if is_valid_cell(board_choose, row, column) == True: 
                board_choose[row][column] = "⛴"
                count += 1
            else:
                print("that spot is already taken. Choose another spot.")

        except ValueError:
            print("Invalid input. Please enter a valid input (e.g. A1, B3, C5, etc.).")

    return board_choose
   

def get_player_move(board_shoot, opponent_board, player):
    '''
    Description:
        Gets the designated player to choose a position on the board 

    Args:
        board_shoot (list): 5x5 grid containing strings
        opponent_board (list): 5x5 grid containing the opponent's ship positions
        player (str): The current player (1 or 2) who is making a move
    Return:
        board_shoot (list): Updated board with the players chosen move
    '''
    while True:
        display_board_shoot(board_shoot)
        try:
            choice = input(f"It is now {player}'s turn, please enter your desired move (e.g. A1, B3, C5, etc.): ").lower()
            if choice == "a1": 
                row, column = 0, 0
            elif choice == "a2":
                row, column = 0, 1
            elif choice == "a3":
                row, column = 0, 2
            elif choice == "a4":
                row, column = 0, 3
            elif choice == "a5":
                row, column = 0, 4
            elif choice == "b1":
                row, column = 1, 0
            elif choice == "b2":
                row, column = 1, 1
            elif choice == "b3":
                row, column = 1, 2
            elif choice == "b4":
                row, column = 1, 3
            elif choice == "b5":
                row, column = 1, 4
            elif choice == "c1":
                row, column = 2, 0
            elif choice == "c2":
                row, column = 2, 1
            elif choice == "c3":
                row, column = 2, 2
            elif choice == "c4": 
                row, column = 2, 3
            elif choice == "c5": 
                row, column = 2, 4
            elif choice == "d1":
                row, column = 3, 0
            elif choice == "d2":
                row, column = 3, 1
            elif choice == "d3":
                row, column = 3, 2
            elif choice == "d4":
                row, column = 3, 3
            elif choice == "d5":
                row, column = 3, 4
            elif choice == "e1": 
                row, column = 4, 0
            elif choice == "e2":
                row, column = 4, 1
            elif choice == "e3":
                row, column = 4, 2
            elif choice == "e4":
                row, column = 4, 3
            elif choice == "e5":
                row, column = 4, 4
            else:
                print("invalid input. Please enter a valid input (e.g. A1, B3, C5, etc.)")
                continue

            if is_valid_cell(board_shoot, row, column) == True: 
                if opponent_board[row][column] == "⛴":
                    opponent_board[row][column] = "X"
                    board_shoot[row][column] = "X"
                    return board_shoot, True                                                                   # Return the updated board and a True value that indicates a hit
                else:
                    board_shoot[row][column] = "O"
                    return board_shoot, False                                                                  # Return the updated board and a False value that indicates a miss
            else:
                print("that spot is already taken. Choose another spot.")

        except ValueError:
            print("Invalid input. Please enter a valid input (e.g. A1, B3, C5, etc.).")

def report_result(result):
    '''
    Description:
        Reports the result of the player's move (hit or miss)
    
    Args:
        result (bool): True if the player hit a ship, False if the player missed
    Returns:
        str: A message indicating whether the player "hit a ship!" or "missed!"
    '''
    if result == True:                     
        return "You hit a ship!"  
    else:
        return "You missed!"  
    
def ships_remaining(board_shoot):
    '''
    Description:
        Counts the number of ships remaining on the board
    
    Args:
        board_shoot (list): 5x5 grid containing strings
    Returns:
        shipsLeft (int): The number of ships remaining on the board
    '''
    shipsLeft = 5
    for row in range(0, 5):
        for col in range(0, 5):
            if board_shoot[row][col] == "X":                                                                   # If the cell contains an "X", it means a ship has been hit
                shipsLeft -= 1
    return shipsLeft

def is_game_over(p1_turns, p2_turns, p1_shipsLeft, p2_shipsLeft):
    '''
    Description:
        Checks if the game is over based on the number of turns left and the number of ships remaining for each player
    
    Args:
        p1_turns (int): The number of turns left for player 1
        p2_turns (int): The number of turns left for player 2
        p1_shipsLeft (int): The number of ships remaining for player 1
        p2_shipsLeft (int): The number of ships remaining for player 2
    Returns:
        bool: True if the game is over, False otherwise
    '''
    if p1_turns == 0 and p2_turns == 0: 
        return True
    elif p1_shipsLeft == 0 or p2_shipsLeft == 0:
        return True
    else:
        return False
    
    
def choose_player():
    '''
    Description:
        Chooses who is player 1 and player 2 

    Args:
        None
    Return:
        player_1 (str): The name of player 1
        player_2 (str): The name of player 2
    '''
    player_1 = input("Player 1, please enter your name: ")
    player_2 = input("Player 2, please enter your name: ")

    return player_1, player_2

def reset_board(board):
    '''
    Description:
        Resets the board to its initial state with all cells marked as "-"

    Args:
        board (list): 5x5 grid containing strings
    Returns:
        board (list): The reset board
    '''
    for row in range(0, 5):
        for col in range(0, 5):
            board[row][col] = "-"
    return board

def main():
    p1_ships = [[ '-' , '-' , '-' , '-' , '-' ], 
                [ '-' , '-' , '-' , '-' , '-' ], 
                [ '-' , '-' , '-' , '-' , '-' ],
                [ '-' , '-' , '-' , '-' , '-' ],
                [ '-' , '-' , '-' , '-' , '-' ]]
    
    p2_ships = [[ '-' , '-' , '-' , '-' , '-' ], 
                [ '-' , '-' , '-' , '-' , '-' ], 
                [ '-' , '-' , '-' , '-' , '-' ],
                [ '-' , '-' , '-' , '-' , '-' ],
                [ '-' , '-' , '-' , '-' , '-' ]]

    p1_shoot = [[ '-' , '-' , '-' , '-' , '-' ], 
                [ '-' , '-' , '-' , '-' , '-' ], 
                [ '-' , '-' , '-' , '-' , '-' ],
                [ '-' , '-' , '-' , '-' , '-' ],
                [ '-' , '-' , '-' , '-' , '-' ]]

    p2_shoot = [[ '-' , '-' , '-' , '-' , '-' ], 
                [ '-' , '-' , '-' , '-' , '-' ], 
                [ '-' , '-' , '-' , '-' , '-' ],
                [ '-' , '-' , '-' , '-' , '-' ],
                [ '-' , '-' , '-' , '-' , '-' ]]
    
    p1_name, p2_name = choose_player()                                                                         # Get the names of player 1 and player 2

    print(f"Welcome to Dot Wars, {p1_name} and {p2_name}!")

    print("Player 1, please choose your five ship locations.")
    p1_ships = place_ships(p1_ships, p1_name)                                                                  # Get the ship locations for player 1

    input("Please press enter to clear the screen and pass the computer to Player 2.")
    print("\n" * 100)                                                                                          # Clears the screen by inserting 100 new lines

    print("Player 2, please choose your five ship locations.")
    p2_ships = place_ships(p2_ships, p2_name)                                                                  # Get the ship locations for player 2

    input("Both players have placed their ships. Please press enter to clear the screen and begin the game of Dot Wars.")
    print("\n" * 100)

    turns = 1                                                                                                  # First turn for the player
    p1_turns = 10                                                                                              # Maximum amount of turns for player 1
    p2_turns = 10                                                                                              # Maximum amount of turns for player 2

    p1_shipsLeft = 5                                                                                           # Maximum amount of ships for player 1   
    p2_shipsLeft = 5                                                                                           # Maximum amount of ships for player 2                                   

    while not is_game_over(p1_turns, p2_turns, p1_shipsLeft, p2_shipsLeft):
        if turns % 2 == 1:                                                                                     # if the number of turns is odd (% 2 == 1), it is player 1's turn. If the number of turns is even, it is player 2's turn.
            current_player_name = p1_name                                                                      # Set the current player name to player 1's name                                      
            current_board = p1_shoot                                                                           # Set the current board to player 1's shooting board
            opponent_board = p2_ships                                                                          # Set player 1's opponent board to player 2's ship board

            if p1_turns == 0:                                                                                  # If player 1 has no turns left, add one to the turn counter and continue to the next section of the loop
                turns += 1
                continue

            turnsLeft = p1_turns                                                                               # Set the number of turns Left to player 1's remaining turns
            opponent_shipsLeft = p2_shipsLeft                                                                  # Set the number of opponent ships left to player 2's remaining ships

        else:
            current_player_name = p2_name                                                                      # Set the current player name to player 2's name
            current_board = p2_shoot                                                                           # Set the current board to player 2's shooting board
            opponent_board = p1_ships                                                                          # Set player 2's opponent board to player 1's ship board

            if p2_turns == 0:                                                                                  # If player 2 has no turns left, add one to the turn counter and continue to the next section of the loop
                turns += 1
                continue

            turnsLeft = p2_turns                                                                               # Set the number of turns Left to player 2's remaining turns
            opponent_shipsLeft = p1_shipsLeft                                                                  # Set the number of opponent ships left to player 1's remaining ships

        input(f"\n Pass the computer to {current_player_name}. Press enter when you are ready.")
        print("\n" * 100)                                                                                      # Clears the screen by inserting 100 new lines


        print(f"\n it is now {current_player_name}'s turn. \n You have {turnsLeft} turns left and your opponent has {opponent_shipsLeft} ships remaining.")

        current_board, result = get_player_move(current_board, opponent_board, current_player_name)            # Get the updated board and result of the player's move

        result_message = report_result(result)                                                                 # Get the result message based on if the player hit or missed a ship
        print(result_message)                                                                                  # Print the result message 

        if turns % 2 == 1:                                                                                     # If the number of turns is odd (% 2 == 1), it is player 1's turn. If the number of turns is even, it is player 2's turn.
            p1_shoot = current_board                                                                           # Set player 1's shooting board to the current board
            p1_turns -= 1                                                                                      # Subtract 1 from player 1's turns 
            p2_shipsLeft = ships_remaining(p1_shoot)                                                           # Calculate the number of ships left for player 2
        else: 
            p2_shoot = current_board                                                                           # Set player 2's shooting board to the current board
            p2_turns -= 1                                                                                      # Subtract 1 from player 2's turns
            p1_shipsLeft = ships_remaining(p2_shoot)                                                           # Calculate the number of ships left for player 1

        turns += 1                                                                                             # Add 1 to the turn counter

    print("Thank you for playing Dot Wars! The game is now over.")

    p1_found = 5 - p2_shipsLeft                                                                                # Calculates the number of ships found by player 1 by subtracting the number of ships left for player 2 from the total number of ships (5)
    p2_found = 5 - p1_shipsLeft 

    print(f"{p1_name} found {p1_found} of {p2_name}'s ships.\n{p2_name} found {p2_found} of {p1_name}'s ships.") 

    if p1_found > p2_found:                                                                                    # If player 1 found more ships than player 2 then player 1 is the winner
        print(f"{p1_name} is the winner!")                                                                      
    elif p2_found > p1_found:                                                                                  # If player 2 found more ships than player 1 then player 2 is the winner
        print(f"{p2_name} is the winner!")
    else:
        print("No one has won. The game is a tie!")

main()