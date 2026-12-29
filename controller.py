# Imports the Board class from BoardSetup.py which contains the game model
from BoardSetup import Board
 
# Import the path to locate the board.txt file
from pathlib import Path 

# Path for board.txt
filename = Path(__file__).parent/"board.txt"

# Creates the game board and loads the board layout from the file above
board = Board()
board.load_board(filename)

# Generates the NPCs for the game 
board.create_npcs()

# Displays the initial board
board.print_board()

# Stores the player object
player = board.player 

# Handles user input for direction and disatnce, and controls movement in the game
def get_direction():
    # Asks the player to input a direction 
    direction = input("Choose a direction: (u)p, (d)own, (l)eft, or (r)ight. Or choose to (q)uit.")

    # Continues to ask the player for a direction while a valid direction in inputed
    while direction not in ["u", "d", "l", "r", "q"]:
        direction = input("Invalid direction. Choose a direction: (u)p, (d)own, (l)eft, or (r)ight. Or choose to (q)uit.")

    # Continues game play until the player chooses to quit or the game ends
    while direction != "q" and not board.game_over:
        # Asks the player to input a distance and checks its valdidty
        try:
            distance = int(input("Select a distance between 1 and 3"))
        except ValueError:
            print("Invalid distance. Choose a distance between 1 and 3")
            continue

        if distance < 1 or distance > 3:
            print("Invalid distance. Choose a distance 1 and 3")
            continue

        # Moves the player based of the distance and direction they chose as long as it is valid 
        player.move(direction, distance, board)

        # Displays the appropiate board message
        if board.message != "":
            print(board.message)

        # If the game is over (e.g. the 20 turns are up or a polluter catches the player), the game is stopped
        if board.game_over:
            break

        # Counts the number of turns a player has taken and prints it to the board
        board.turns += 1
        print("Turn: " + str(board.turns) + " of 20")

        # Checks if the player has reached their turn limit, and stops the game if they have
        if board.turns >= 20:
            print(board.message)
            break

        # Moves all the NPCs after each of the player's turns
        board.move_npcs()

        # Displays an updated board
        board.print_board()

        print("Repair materials: ", player.repair_materials)

        # Asks the player to input the direction for their next turn
        direction = input("Choose a direction: (u)p, (d)own, (l)eft, or (r)ight. Or choose to (q)uit.")

    # Prints the player's final score
    print("Final score: " + str(player.score))

# Calls the function to start the game
get_direction()
        
