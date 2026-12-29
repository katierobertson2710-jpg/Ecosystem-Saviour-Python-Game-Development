# Imports the tkinter library used to create the GUI
import tkinter as tk

# Imports the path library to locate the board and image files
from pathlib import Path

# Imports the used classes from the BoardSetup.py
from BoardSetup import Fixed, RepairStation, Forest, IntelligentPolluter, Board

# View component of the MVC design that displays the board and handles all GUI input
class gameView(tk.Frame):
    # Creates and lays out all the widgets used in the game window
    def __init__(self, parent, board):
        super().__init__(parent, bg = "#FFB3D9")
        # Stores the references back to the parent window and game board
        self.parent = parent 
        self.board = board

        # Creates an empty list for all the labels in the board 
        self.labels = []

        # Expands the game view to fill the main window
        self.pack(expand=True, fill="both", padx=10, pady=10)

        # Configures the sizing of the rows and columns as the window exapnds
        self.columnconfigure(0, weight = 1)
        self.rowconfigure(0, weight = 0)
        self.rowconfigure(1, weight = 0)
        self.rowconfigure(2, weight = 1)
        self.rowconfigure(3, weight = 0)
        self.rowconfigure(4, weight = 0)

        # Creates the title displayed at the top of the widnow
        self.heading = tk.Label(self, text = "Ecosystem Saviour", font = ("Brush Script MT Italic", 55, "bold"), bg = "#FFB3D9", fg = "#D6006F")

        # Places the game title in the first row of the tkinter window
        self.heading.grid(row = 0, column = 0, sticky = "nsew", pady = (5, 15))

        self.status_label = tk.Label(self, text ="", bg = "#FFB3D9", fg = "#5B1A5E", font = ("Arial", 12, "bold"))

        self.status_label.grid(row = 1, column = 0, sticky = "ew", pady = (0,5))

        # Frame used to hold the game board
        self.board_frame = tk.Frame(self, bg = "#FFB3D9")

        self.board_frame.grid(row = 2, column = 0, sticky = "nsew", padx = 10, pady = 5)

        # Displays messages to the player
        self.message_label = tk.Label(self, text = "", bg = "#FFB3D9", fg = "#D6006F", font = ("Arial", 11, "bold"))

        self.message_label.grid(row = 4, column = 0, pady = 5)

        # Loads the images, creates the board, creates the controls and updates the board
        self.load_images()
        self.create_board()
        self.create_controls()
        self.update_board()

    # Loads all the images files used to represent the board items
    def load_images(self):
        # Locations of the images folder
        image_folder = Path(__file__).parent/"Images"

        # Dictionary which maps the baord symbols to a corresponding image file
        self.images = {"-": tk.PhotoImage(file=image_folder/"blank.png"), 
                       # Image: Screenshot of #FF3D9A Colour Hex 
                       "P": tk.PhotoImage(file=image_folder/"player.png"),
                       # Image: 'Twiggy' by GrafxKid, via itch.io, licensed under CC BY 4.0
                       "M": tk.PhotoImage(file=image_folder/"mountain.png"),
                       # Image: 'Glitch Alpine Landscape (SVG) by Tiny Speck, via opengameart.org, licensed under CC BY 4.0 
                       "L": tk.PhotoImage(file=image_folder/"lake.png"),
                       # Image: 'Animated 2D Water' by KingCreator11, via opengameart.org, licensed under CC BY 4.0 
                       "R": tk.PhotoImage(file=image_folder/"repair.png"),
                       # Image: 'Heart Pixel Art' by Flixberry Entertainment, via opengameart.org, licensed under CC BY 4.0 (Then adjusted to appear pink using Microsoft Copilot)
                       "HF": tk.PhotoImage(file=image_folder/"healthy.png"),
                       # Image: 'Pixel Art Tree 48x48PX' by overcrafted, via opengameart.org, licensed under CC BY 4.0 
                       "SF": tk.PhotoImage(file=image_folder/"sick.png"),
                       # Image: 'Pixel Art Tree 48x48PX' by overcrafted, via opengameart.org, licensed under CC BY 4.0 (Then adjusted to appear pink and sick using Microsoft Copilot)
                       "N": tk.PhotoImage(file=image_folder/"npc.png"),
                       # Image: 'Robot JS' by GrafxKid, via itch.io, licensed under CC BY 4.0 (Then adjusted to appear purple using Microsoft Copilot)
                       "I": tk.PhotoImage(file=image_folder/"intelligent.png")
                       # Image: 'Gum Bot' by GrafxKid, via itch.io, licensed under CC BY 4.0 (Then adjusted to appear pink using Microsoft Copilot)
                       }

    # Creates the board using Tkinter labels
    def create_board(self):
        for i in range (8):
            # Sets the size of the baord squares
            self.board_frame.rowconfigure(i, weight = 1, minsize = 56, uniform = "board")

            self.board_frame.columnconfigure(i, weight = 1, minsize = 56, uniform = "board")

        for row in range(8):
            label_row = []

            for column in range(8):
                # Creates a label to represent a board sqaure
                label = tk.Label(self.board_frame, image = self.images["-"], bg = "#FF3D9A", bd =0)

                label.grid(row = row, column = column, sticky = "nsew", padx = 1, pady = 1)

                label_row.append(label)

            self.labels.append(label_row)

    # Returns the NPC at a given board position
    def get_npc(self, row, column):
        for npc in self.board.npcs:
            if npc.get_position() == (row, column):
                return npc
        return None 

    # Determines which image should be displayed at which board position
    def get_image_code(self, row, column):
        # Retrieves the board object at its specified position
        item = self.board.grid[row][column]
        image_code = "-"

        if isinstance(item, Fixed):
            if item.fixed_type == "Mountain":
                image_code = "M"
            elif item.fixed_type == "Lake":
                image_code = "L"
        elif isinstance(item, RepairStation):
            image_code = "R"
        elif isinstance(item, Forest):
            if item.healthy:
                image_code = "HF"
            else:
                image_code = "SF"

        # Checks whether an NPC occupues this square
        npc = self.get_npc(row, column)

        if npc is not None:
            if isinstance(npc, IntelligentPolluter):
                image_code = "I"
            else:
                image_code = "N"

        if self.board.player.get_position() == (row, column):
            image_code = "P"

        return image_code

    # Updates the status display with the number of turns remaining, current score and number of repair materials
    def update_status(self):
            materials = self.board.player.repair_materials

            # Updates the status information of turns, score, and repair materials to the player
            self.status_label.config(text = ("Turn: " + str(self.board.turns) + " of 20" + "\nScore: " + str(self.board.player.score) + "\nRepair materials: " + str(materials)))

    # Updates the board images to match the current game state
    def update_board(self):
        for row in range(8):
            for column in range(8):
                image_code = self.get_image_code(row, column)

                # Changes the image displayed for a board square
                self.labels[row][column].config(image=self.images[image_code])

        self.update_status()

    # Creates the widgets used to recieve player input 
    def create_controls(self):
        # Frame containing input controls and buttons
        controls_frame = tk.Frame(self, bg = "#C9A7FF", bd = 4, relief = "flat")

        controls_frame.grid(row = 3, column = 0, sticky = "ew", padx = 10, pady = 10)

        direction_label = tk.Label(controls_frame, text = "Enter a direction: (u)p, (d)own, (l)eft or (r)ight", bg ="#C9A7FF", fg = "#5B1A5E", font = ("Arial", 11, "bold"))

        direction_label.grid(row = 0, column = 0, padx = 5, pady = 5)

        # Entry box used to enter movement direction 
        self.direction_entry = tk.Entry(controls_frame, width = 5, bg = "#F8D3E6", fg = "#FF3D9A", font = ("Arial", 12, "bold"), bd = 3)

        self.direction_entry.grid(row = 0, column = 1, padx = 5, pady = 5)

        distance_label = tk.Label(controls_frame, text = "Enter a distance between 1 and 3", bg ="#C9A7FF", fg = "#5B1A5E", font = ("Arial", 11, "bold"))

        distance_label.grid(row = 0, column = 2, padx = 5, pady = 5)

        # Entry box used to enter movement distance
        self.distance_entry = tk.Entry(controls_frame, width = 5, bg = "#F8D3E6", fg = "#FF3D9A", font = ("Arial", 12, "bold"), bd = 3)
        
        self.distance_entry.grid(row = 0, column = 3, padx = 5, pady = 5)

        # Executes desired player movement when clicked
        move_button = tk.Button(controls_frame, text="Move", command=self.take_turn, bg = "#FF3D9A", fg = "#333333", font = ("Arial", 11, "bold"), bd = 4)

        move_button.grid(row = 0, column = 4, padx = 5, pady = 5)

        # Quits the game when clicked
        quit_button = tk.Button(controls_frame, text="Quit", command=self.quit_game, bg = "#9AD8FF", fg = "#333333", font = ("Arial", 11, "bold"), bd = 4)

        quit_button.grid(row = 0, column = 5, padx = 5, pady = 5)

    # Processes a player turn and updates the game state 
    def take_turn(self):
        # Removes the previous message so the screen is not overrun with messages
        self.board.message = ""

        # Prevents further action after the game is over
        if self.board.game_over:
            self.show_board_message()
            return 

        # Reads what distance and direction the player has inputed and checks they are valid before moving them there
        direction = self.direction_entry.get()
        distance_enter = self.distance_entry.get()

        if direction not in ["u", "d", "l", "r"]:
            self.message_label.config(text ="Invalid direction. Choose a direction: (u)p, (d)own, (l)eft, or (r)ight.")
            return

        try:
            distance = int(distance_enter) 

        except ValueError:
            self.message_label.config(text ="Invalid distance. Select a distance between 1 and 3")
            return 

        if distance < 1 or distance > 3:
            self.message_label.config(text ="Invalid distance. Select a distance between 1 and 3")
            return 

        # Moves the player according to their chosen direction and distance
        self.board.player.move(direction, distance, self.board)

        # Checks whether the player entered a sick forest
        if self.board.game_over:
            self.update_board()
            self.show_board_message()
            return 

        # Checks whether the player has collided with an NPC
        if self.board.player_collision():
            self.update_board()
            self.show_board_message()
            return 

        # Increases the turn count 
        self.board.turns += 1

        # Checks the turn count
        if self.board.check_turn_count():
            self.update_board()
            self.show_board_message()
            return

        # Moves the NPCs
        self.board.move_npcs()

        # Checks whether an NPC has collided with the player
        if self.board.player_collision():
            self.board.game_over = True 

        # Refreshes the board display 
        self.update_board()

        self.show_board_message()

        # Empties both of the entry widgets 
        self.direction_entry.delete(0, tk.END)
        self.distance_entry.delete(0, tk.END)

    # Displays the latest game message to the player
    def show_board_message(self):
        self.message_label.config(text = self.board.message)

    # Quits the game and displays the final score
    def quit_game(self):
        self.board.game_over = True 

        self.message_label.config(text = "You have chosen to quit the game. Final score: " +  str(self.board.player.score))

# Creates the game window ans starts the GUI version of the game
def main():
    root = tk.Tk()

    root.title("Ecosystem Saviour")
    root.geometry("950x1150")
    root.configure(bg = "#FFB3D9")

    filename = Path(__file__).parent/"board.txt"

    board = Board()
    board.load_board(filename)
    board.create_npcs()

    view = gameView(root, board)

    root.mainloop()

if __name__ == "__main__":
    main()