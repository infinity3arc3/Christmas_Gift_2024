from tkinter import *
import sys
import math
import time
        


#constant for size of boxes and number of pieces
PIXEL = 20

class grid_location:
    def __init__(self, name = 'name', x1 = 0, y1 = 0, x2 = 0, y2 = 0, fulfilled = 'unfilled'):
        self.name = name
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.fulfilled = fulfilled

class game_board:
    def __init__(self, size, gamemode = 1):
        self.size = int(size)
        self.gamemode = gamemode #Part2 for determining number of players, default 1
        self.team_toggle = 'team1'
        self.stored_grid = grid_location()
        self.stored_moves = []
        self.grid = [[grid_location()]*self.size for index in range(self.size)]
        self.window = Tk()
        self.Canvas = Canvas(self.window)
        self.Canvas.bind("<Button-1>", self.click_event)

        #team1 - top left
        self.team1_start = []
        
        #team2 - bottom right
        self.team2_start = []

    def create_board(self):
        self.Canvas.pack()

        #create the board (can be checkered by modifying color but will update as all white for now)
        color = 'light yellow'
        for columns in range(self.size):
            for rows in range(self.size):
                name = chr(rows + 65) + str(columns + 1)
                x1 = rows * PIXEL
                y1 = columns * PIXEL
                x2 = x1 + PIXEL
                y2 = y1 + PIXEL
                
                self.grid[columns][rows] = grid_location(name, x1, y1, x2, y2, 'unfilled')
                self.Canvas.create_rectangle((x1, y1, x2, y2), fill=color)


        #add in labels to dimensions
        for columns in range(self.size):
            x1 = columns * PIXEL + PIXEL/2
            y1 = self.size * PIXEL + PIXEL/2
            self.Canvas.create_text(x1, y1, text = chr(columns + 65))

        for rows in range(self.size):
            x1 = self.size * PIXEL + PIXEL/2
            y1 = rows * PIXEL + PIXEL/2
            self.Canvas.create_text(x1, y1, text = rows + 1)

        #add in player set
        x1 = self.size * PIXEL + 4 * PIXEL
        y1 = 3 * PIXEL
        self.Canvas.create_text(x1, y1, text = "Player 1")
        x1 = x1 + 2 * PIXEL
        x2 = x1 + PIXEL
        y2 = y1 + PIXEL
        self.Canvas.create_rectangle((x1, y1, x2, y2), fill="white")

        x1 = self.size * PIXEL + 4 * PIXEL
        y1 = 7 * PIXEL
        self.Canvas.create_text(x1, y1, text = "Player 2")
        x1 = x1 + 2 * PIXEL
        x2 = x1 + PIXEL
        y2 = y1 + PIXEL
        self.Canvas.create_rectangle((x1, y1, x2, y2), fill="black")

        #place starting indicator
        y1 = 3 * PIXEL
        y2 = y1 + PIXEL
        self.Canvas.create_oval((x1, y1, x2, y2), fill='red')

        self.window.update()
        self.begin_game()

    def begin_game(self):
        #place pieces on the board
        #team1
        self.place_piece(0, 0, 'team1')
        self.place_piece(1, 0, 'team1')
        self.place_piece(2, 0, 'team1')
        self.place_piece(3, 0, 'team1')
        self.place_piece(0, 1, 'team1')
        self.place_piece(1, 1, 'team1')
        self.place_piece(2, 1, 'team1')
        self.place_piece(0, 2, 'team1')
        self.place_piece(1, 2, 'team1')
        self.place_piece(0, 3, 'team1')

        #team2
        self.place_piece(self.size - 1, self.size - 1, 'team2')
        self.place_piece(self.size - 2, self.size - 1, 'team2')
        self.place_piece(self.size - 3, self.size - 1, 'team2')
        self.place_piece(self.size - 4, self.size - 1, 'team2')
        self.place_piece(self.size - 1, self.size - 2, 'team2')
        self.place_piece(self.size - 2, self.size - 2, 'team2')
        self.place_piece(self.size - 3, self.size - 2, 'team2')
        self.place_piece(self.size - 1, self.size - 3, 'team2')
        self.place_piece(self.size - 2, self.size - 3, 'team2')
        self.place_piece(self.size - 1, self.size - 4, 'team2')

        self.turn_player = 'team1'
        self.update_board()
        self.window.mainloop()


    def click_event(self, event):
        x1 = (event.x//PIXEL) * PIXEL
        y1 = (event.y//PIXEL) * PIXEL
        legal_moves = []

        for columns in range(self.size):
            for rows in range (self.size):
                if (x1 == self.grid[columns][rows].x1):
                    if (y1 == self.grid[columns][rows].y1):
                        #assign current grid item
                        former_grid = self.grid[columns][rows]

                        #select the pawn to be moved and store it
                        if (former_grid.fulfilled == self.team_toggle):
                            self.stored_grid = former_grid
                            
                            #find viable spaces
                            adjacent, jumps = self.legal_list(former_grid)
                            for index in adjacent:
                                legal_moves.append(index)
                                index.fulfilled = 'available'
                            for index in jumps:
                                other_jumps = self.jump_again(index, legal_moves)
                            
                            self.stored_moves = legal_moves

                            self.update_board()
                                
                        #select where to move the pawn
                        elif (former_grid in self.stored_moves):
                            self.move_piece(self.stored_grid, former_grid, self.team_toggle)

                            #check for victory
                            win = self.check_win_condition(self.team_toggle)
                            if (win == True):
                                break
                            
                            #reset to pick new piece on other team
                            #set coord values for player turn indicator
                            x1 = self.size * PIXEL + 6 * PIXEL
                            x2 = x1 + PIXEL
                            y1_team1 = 3 * PIXEL
                            y2_team1 = y1_team1 + PIXEL
                            y1_team2 = 7 * PIXEL
                            y2_team2 = y1_team2 + PIXEL

                            
                            #toggle variables based on turn
                            if (self.team_toggle == 'team1'):
                                self.Canvas.create_rectangle((x1, y1_team1, x2, y2_team1), fill="white")
                                self.Canvas.create_oval((x1, y1_team2, x2, y2_team2), fill='red')
                                self.team_toggle = 'team2'
                            else:
                                self.Canvas.create_rectangle((x1, y1_team2, x2, y2_team2), fill="black")
                                self.Canvas.create_oval((x1, y1_team1, x2, y2_team1), fill='red')
                                self.team_toggle = 'team1'

                            #check if ai palyer is enabled, if so, player 2 ai action is taken
                            if (int(self.gamemode) == 1 and self.team_toggle == 'team2'):
                                ai_action = self.make_a_move()


    def check_win_condition(self, turn_player):
        #set coordinates for possible win message
        x1 = self.size * PIXEL + 6 * PIXEL
        y1 = PIXEL
                            
        #check that each piece is filled
        if (turn_player == 'team1'):
            #all team1 pieces in bottom right
            for checks in self.team2_start:
                if (checks.fulfilled != 'team1'):
                    return False

            #display message
            self.Canvas.create_text(x1, y1, text = "Player 1 wins")
            print('\nPLAYER 1 WINS!')
            return True
        
        elif (turn_player == 'team2'):
            #all team2 pieces in top left
            for checks in self.team1_start:
                if (checks.fulfilled != 'team2'):
                    return False
                
            #display message
            self.Canvas.create_text(x1, y1, text = "Player 2 wins")
            print('\nPLAYER 2 WINS!')
            return True

    def legal_list(self, grid_location):
        #maximum pixel range for adjacent
        x1_minimum = grid_location.x1 - PIXEL
        y1_minimum = grid_location.y1 - PIXEL
        x1_maximum = grid_location.x1 + PIXEL
        y1_maximum = grid_location.y1 + PIXEL

        #add all grid locations to a list that fit the range
        possible_moves = []
        jump_moves = []
        filled_spaces = []
        for columns in range(self.size):
            for rows in range (self.size):
                if (x1_minimum <= self.grid[columns][rows].x1 <= x1_maximum):
                    if (y1_minimum <= self.grid[columns][rows].y1 <= y1_maximum):
                        #adjacent space found, now check if filled
                        if (self.grid[columns][rows].fulfilled == 'unfilled' or
                            self.grid[columns][rows].fulfilled == 'former' or
                            self.grid[columns][rows].fulfilled == 'available'):
                            possible_moves.append(self.grid[columns][rows])
                        #if filled, check for jump space
                        else:
                            filled_spaces.append(self.grid[columns][rows])

        #check for jump locations
        for index in filled_spaces:
            #determine direction
            horizontal = index.x1 - grid_location.x1
            vertical = index.y1 - grid_location.y1

            horizontal = horizontal + index.x1
            vertical = vertical + index.y1

            for columns in range(self.size):
                for rows in range (self.size):
                    if (horizontal == self.grid[columns][rows].x1):
                        if (vertical == self.grid[columns][rows].y1):
                            if (self.grid[columns][rows].fulfilled == 'unfilled'or
                                self.grid[columns][rows].fulfilled == 'former'):
                                jump_moves.append(self.grid[columns][rows])

        return possible_moves, jump_moves
        

    def jump_again(self, grid_location, legal_moves):
        grid_location.fulfilled = 'available'
        legal_moves.append(grid_location)
        
        for columns in range(self.size):
            for rows in range (self.size):
                adjacent, keep_going = self.legal_list(grid_location)

        for index in keep_going:
            if (index.fulfilled == 'unfilled'):
                other_jumps = self.jump_again(index, legal_moves)
                
        return legal_moves
    
    def update_board(self):
        
        
        for columns in range(self.size):
            for rows in range (self.size):
                x1 = self.grid[columns][rows].x1
                y1 = self.grid[columns][rows].y1
                x2 = self.grid[columns][rows].x2
                y2 = self.grid[columns][rows].y2
                if (self.grid[columns][rows].fulfilled == 'team1'):
                    self.Canvas.create_rectangle((x1, y1, x2, y2), fill='light yellow')
                    self.Canvas.create_oval((x1, y1, x2, y2), fill='white')
                elif (self.grid[columns][rows].fulfilled == 'team2'):
                    self.Canvas.create_rectangle((x1, y1, x2, y2), fill='light yellow')
                    self.Canvas.create_oval((x1, y1, x2, y2), fill='black')
                elif (self.grid[columns][rows].fulfilled == 'former'):
                    self.Canvas.create_rectangle((x1, y1, x2, y2), fill='orange')
                    self.grid[columns][rows].fulfilled = 'unfilled'
                elif (self.grid[columns][rows].fulfilled == 'available'):
                    self.Canvas.create_rectangle((x1, y1, x2, y2), fill='green')
                    self.grid[columns][rows].fulfilled = 'unfilled'
                else:
                    self.Canvas.create_rectangle((x1, y1, x2, y2), fill='light yellow')

        self.window.update()
        

    def place_piece(self, row, column, alignment):
        #change fulfillment of the grid
        self.grid[column][row].fulfilled = alignment
        if (alignment == 'team1'):
            self.team1_start.append(self.grid[column][row])
        else:
            self.team2_start.append(self.grid[column][row])

        #update grid to reflect changes
        self.update_board()

    def move_piece(self, former_grid, new_grid, alignment):
        #change fulfillment of the grid
        former_grid.fulfilled = 'former'
        new_grid.fulfilled = alignment

        #update grid to reflect changes
        self.update_board()

    #Part 2

    def make_a_move(self):
        #first read the board state for pieces
        pieces = []
        for columns in range(self.size):
            for rows in range (self.size):
                if (self.grid[columns][rows].fulfilled == 'team2'):
                    pieces.append(self.grid[columns][rows])
                    
        #now that all pieces accounted for, begin searching each pieces best option
        optimal_plays = []
        for pawn in pieces:
            #refresh game board removing current available pieces
            self.update_board()
            #find best
            optimal_plays.append(self.minimax_search(pawn, 'maximum'))

        #value the moves against one another by examining board states
        best = self.utility(pieces, optimal_plays)
         
        #make the move that is best
        self.move_piece(pieces[best], optimal_plays[best], 'team2')


        #set coord values for player turn indicator
        x1 = self.size * PIXEL + 6 * PIXEL
        x2 = x1 + PIXEL
        y1_team1 = 3 * PIXEL
        y2_team1 = y1_team1 + PIXEL
        y1_team2 = 7 * PIXEL
        y2_team2 = y1_team2 + PIXEL
        self.Canvas.create_rectangle((x1, y1_team2, x2, y2_team2), fill="black")
        self.Canvas.create_oval((x1, y1_team1, x2, y2_team1), fill='red')
        self.team_toggle = 'team1'

    def minimax_search(self, piece, maxmin):
        #take the current pawn and find each movement option it has
        adjacent, jumps = self.legal_list(piece)
        legal_moves = []
        for index in adjacent:
            legal_moves.append(index)
            index.fulfilled = 'available'
        for index in jumps:
            legal_moves = self.jump_again(index, legal_moves)

        #now that each movement is laid out, find best one
        if (len(legal_moves) > 1):
            optimal_play = legal_moves[0]
            for move in legal_moves:
                if (self.distance_from_goal(optimal_play) > self.distance_from_goal(move) and
                    maxmin == 'maximum'):
                    optimal_play = move
                elif (self.distance_from_goal(optimal_play) < self.distance_from_goal(move) and
                    maxmin == 'minimum'):
                    optimal_play = move
        else:
            optimal_play = piece
        #with the closest the current pawn can get from the goal area realized, time to compare against other pieces
        return optimal_play
        
    def distance_from_goal(self, grid_location):
        #determine distance of piece from each goal space assuming player 2
        distance = []
        for teamstart in self.team1_start:
            x_square = (grid_location.x1 - teamstart.x1) ** 2
            y_square = (grid_location.y1 - teamstart.y1) ** 2
            distance.append(math.sqrt(x_square + y_square))
        #determine least amount of distance
        distance_closest = distance[0]
        for target in distance:
            if (distance_closest > target):
                distance_closest = target
        
        return distance_closest
    
    def utility(self, pieces, optimal_plays):
        #check each piece with their best play against one another
        #gather current distances of all positions
        current_distance_sum = 0
        for pawn in pieces:
            current_distance_sum += self.distance_from_goal(pawn)

        #subtract each difference in distances from the current total to find the lowest
        current_best = current_distance_sum
        best = 0
        for index in range(len(pieces)):
            difference = self.distance_from_goal(pieces[index]) - self.distance_from_goal(optimal_plays[index])
            new_distance_sum = current_distance_sum - difference
            if (new_distance_sum < current_best):
                best = index

        return best
        
#test code apply to sys.argv[1]
game_example = game_board(10, 2)
game_example.create_board()
