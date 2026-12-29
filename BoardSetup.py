#Imports the random module to generate the two random numbers for the (x,y) position of the NPCs
import random 

# Parent class called BoardItem used to store the position and symbol of all the board items
class BoardItem:
    # Stores the board position and symbol for the item
    def __init__(self, row, column, letter):
        self.row = row
        self.column = column
        self.letter = letter

    # Returns the current board position of an item
    def get_position(self):
         return (self.row, self.column)

    # Returns the symbol used when the item is displayed
    def __str__(self):
         return self.letter 

# Represents the mountain and lake items on the board
class Fixed(BoardItem):
    # Stores the board position and type of fixed item
    def __init__(self, row, column, fixed_type):
        super().__init__(row, column, "")
        self.fixed_type = fixed_type

        # Decides whether a fixed item is a mountain or a lake
        if fixed_type == "Mountain":
             self.letter = "M"
        elif fixed_type == "Lake":
             self.letter = "L"

# Represents a repair station that supplies repair materials
class RepairStation(BoardItem):
     # Stores the board position and symbol
     def __init__(self, row, column):
        super().__init__(row, column,"R")

# Represents a forest item which may be either healthy or sick
class Forest(BoardItem):
     # Stores the board position and type of forest
     def __init__(self, row, column, healthy):
        super().__init__(row, column, "")
        self.healthy = healthy

        # Decides if a forest is healthy or sick
        if healthy: 
            self.letter = "HF"
        else:
            self.letter = "SF"

     # Makes a healthy forest sick
     def make_sick(self):
          self.healthy = False
          self.letter = "SF"

     # Repairs a sick forest to be healthy
     def repair(self):
          self.healthy = True 
          self.letter = "HF"

# Represents a polluter NPC 
class NPC(BoardItem):
     # Stores the board position and symbol
     def __init__(self, row, column):
            super().__init__(row, column, 'N')    

     # Randoml chooses the direction and distance the NPC will move in
     def choose_direction(self, board):
          directions = ["u", "d", "l", "r"]

          direction = random.choice(directions)
          distance = random.randint(1,3)

          return direction, distance

     # Moves the NPC and handles any effects caused by the movement
     def move(self, board):

          direction, distance = self.choose_direction(board)

          for i in range(distance):
               if direction == "u":
                    new_row = self.row - 1
                    new_column = self.column 
               elif direction == "d":
                    new_row = self.row + 1
                    new_column = self.column 
               elif direction == "l":
                    new_row = self.row
                    new_column = self.column -1
               elif direction == "r": 
                    new_row = self.row
                    new_column = self.column + 1

               # Stops the player from leaving the boundaries of the board
               if (new_row <0 or new_row >= len(board.grid) or new_column <0 or new_column >= len(board.grid[0])):
                    break 

               next_square = board.grid[new_row][new_column]

               # Stops a NPC from being able to go on a fixed item
               if isinstance(next_square, Fixed):
                    break

               self.row = new_row
               self.column = new_column

               # Ends the game if an NPC collides with a player
               if board.player_collision():
                    board.game_over = True
                    board.message = "Game over! You have collided with a polluter. Final score: " + str(board.player.score)
                    return

               current_square = board.grid[self.row][self.column]

               # Makes a healthy forest sick if an NPC moves on it
               if isinstance(current_square, Forest) and current_square.healthy:
                    current_square.make_sick()
                    if board.message == "":
                         board.message = "A polluter has made a healthy forest sick"
                    return

# Represents an intelligent polluter NPC 
class IntelligentPolluter(NPC): 
     # Stores the position and symbol
     def __init__(self, row, column):
          super().__init__(row, column)
          self.letter = "I"

     # Chooses a direction that moves the intelligent NPC closer to the player and the healthy forests
     def choose_direction(self, board):
          # Uses the player's position as the target
                    target_row, target_column = board.player.get_position()
          
                    # Calulates the distance from the Intelligent NPC to the player
                    closest_distance = abs(target_row - self.row) + abs(target_column - self.column)
          
                    # Check all healthy forests
                    for row in board.grid:
                         for item in row:
          
                              # Only searches for healthy forests
                              if isinstance(item, Forest) and item.healthy:
          
                                   # Calculates the distance between from the Intelligent NPC to the healthy forest
                                   distance = abs(item.row - self.row) + abs(item.column - self.column)
          
                                   # If the distance to the healthy forest is closer that the distance to the player, make this the new target
                                   if distance < closest_distance:
                                        closest_distance = distance
                                        target_row = item.row
                                        target_column = item.column
          
                    # Calculates the row and column differences between the NPC and its target
                    row_difference = target_row - self.row
                    column_difference = target_column - self.column
          
                    # Chooses whether to move up, down, left, or right
                    if row_difference ** 2 >= column_difference ** 2:
                         if row_difference > 0:
                              direction = "d"
                         else:
                              direction = "u"
                    else:
                         if column_difference > 0:
                              direction = "r"
                         else:
                              direction = "l"
          
                    # Randomly chooses how many squares the NPC should move
                    distance = random.randint(1, 3)
          
                    return direction, distance

# Represents the player and manages their movement, counts score and repair materials
class Player(BoardItem):
     # Stores the position and symbol
     def __init__(self, row, column):
            super().__init__(row, column, 'P')
            self.repair_materials = 0
            self.score = 0

     # Moves the player around the board based on their input
     def move(self, direction, distance, board):
     
          # Loop to move the player in the chosen direction and distance based on their keyboard input 
          for i in range(distance):
               if direction == "u":
                    new_row = self.row - 1
                    new_column = self.column 
               elif direction == "d":
                    new_row = self.row + 1
                    new_column = self.column 
               elif direction == "l":
                    new_row = self.row
                    new_column = self.column -1
               elif direction == "r": 
                    new_row = self.row
                    new_column = self.column + 1

               # Stops the player from leaving the boundaries of the baord
               if (new_row <0 or new_row >= len(board.grid) or new_column <0 or new_column >= len(board.grid[0])):

                    board.message = ("You cannot move outside the board")
                    return 
                                
               next_square = board.grid[new_row][new_column]

               # Stops the player from being able to go on a fixed item
               if isinstance(next_square, Fixed):
                    board.message = "You cannot move here. A mountain or lake is blocking your path. Please try again."
                    return

               self.row = new_row
               self.column = new_column

               # Ends the game if a player collides with an NPC
               if board.player_collision():
                    board.game_over = True
                    board.message = "Game over! You have collided with a polluter. Final Score " + str(self.score)
                    return

               current_square = board.grid[self.row][self.column]

               # Counts and displays a player's repair materials 
               if isinstance(current_square, RepairStation):
                    if self.repair_materials == 0:
                         self.repair_materials = 1
                         board.message = "You have collected repair materials"
                    else:
                         board.message = "You are already carrying repair materials"

               # Repairs a sick forest of the player has repair materials
               if isinstance(current_square, Forest):
                    if not current_square.healthy:
                         if self.repair_materials > 0:
                              current_square.repair()
                              self.repair_materials -= 1
                              self.score += 1
                              board.message = "You repaired a sick forest"
               
                              # Adds two points to the players score when they repair all the sick forests on the board
                              if board.count_sick_forests() == 0:
                                   self.score += 2
                                   board.game_over = True 
                                   board.message = "All sick forests have been repaired. You have gained a two-point bonus."
                                   return
                         else:
                              # Ends the game if the player tries to go on a sick forest without repair materials
                              board.game_over = True 
                              board.message = "Game over! You have entered a sick forest without repair materials. Final score: " + str(self.score)
                              return

# Represents the board the player will play on
class Board:
     # Stores the board layout, player position, NPCs and game state
     def __init__(self):
          self.grid = []
          self.player = Player(0,0)
          self.npcs = []
          self.turns = 0 
          self.game_over = False
          self.message = ""

     # Counts the number of sick forests on the board
     def count_sick_forests(self):
          count = 0 

          for row in self.grid:
               for item in row:
                    if isinstance(item, Forest) and not item.healthy:
                         count += 1
          return count

     # Loads the board layout from a text file called board.txt
     def load_board(self, filename):
               with open(filename, "r") as file:
                    for row_number, line in enumerate(file):
                         row =[]
                         for column_number, square in enumerate(line.strip().split(",")):
                              item = self.create_item(square, row_number, column_number)
                              row.append(item)

                         self.grid.append(row)

     # Creates the symbol objects from the board file
     def create_item(self, square, row, column):
               if square == "M": 
                    return Fixed(row, column, "Mountain")
               elif square == "L":
                    return Fixed(row, column, "Lake")
               elif square == "R": 
                    return RepairStation(row, column)
               elif square == "HF":
                    return Forest(row, column, True)
               elif square == "SF": 
                    return Forest(row, column, False)
               elif square == "-":
                    return "-"

     # Creates the NPCs for the game and places them on random, unoccupied board spaces 
     def create_npcs(self):
          for i in range(3):

               while True:
                    row = random.randint(0, len(self.grid) - 1)
                    column = random.randint(0, len(self.grid[0]) -1)

                    square = self.grid[row][column]

                    occupied = False 

                    for npc in self.npcs:
                         if npc.get_position() == (row,column):
                              occupied = True 

                    if not occupied and square == "-" and (row, column) != (0,0):

                         if i == 0: 
                              self.npcs.append(IntelligentPolluter(row, column))
                         else: 
                              self.npcs.append(NPC(row, column))
                         break 

     # Moves polluters every turn of the game
     def move_npcs(self):
          for npc in self.npcs:
               if self.game_over:
                    break 
               npc.move(self)

     # Returns a value of either true or false depending on if a player has collided with an NPC or not
     def player_collision(self):
          for npc in self.npcs:
               if npc.get_position() == self.player.get_position():
                    return True
          return False

     # Checks if the player has used up all their turns 
     def check_turn_count(self):
          if self.turns >= 20:
               self.game_over = True
               self.message = ("Game over! You have reached 20 turns. Final score: " + str(self.player.score))
               return True 
          return False


     # Prints a text representation of the current board state
     def print_board(self):
          for row in range(len(self.grid)):
               for column in range(len(self.grid[row])):
                    if self.player.get_position() == (row, column):
                         symbol = "P"
                    else:
                         symbol = None
                         for npc in self.npcs:
                              if npc.get_position() == (row, column):
                                   symbol = str(npc)
                                   break

                         if symbol is None:
                              square = self.grid[row][column]
                              symbol = str(square) if square is not None else "-"

                    print(symbol, end=" ")
               print()


