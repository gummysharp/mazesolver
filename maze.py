from cell import Cell
from graphics import Point, Window
import time, random


class Maze:
    def __init__(self, x1, y1, num_cols, num_rows, cell_size_x, cell_size_y, win:Window=None, seed=None):
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__cells = []
        if seed:
             random.seed(seed)
        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0,0)
        self.__reset_visited()
        self.__solve_r(0,0)
    
    def __create_cells(self):
        for x in range(self.__num_cols):
            self.__cells.append([])
            for y in range(self.__num_rows):
                self.__cells[x].append(Cell(self.__win))
                self.__draw_cell(x, y)
    
    def __draw_cell(self, x, y):
            # Cell.draw(x1,y1,x2,y2)
            p1 = Point(self.__x1, self.__y1) + Point(x * self.__cell_size_x, y * self.__cell_size_y)
            p2 = p1 + Point(self.__cell_size_x, self.__cell_size_y)
            self.__cells[x][y].draw(*p1.split(), *p2.split())
            self.__animate()
    
    def __animate(self):
         if not self.__win:
              return
         self.__win.redraw()
         time.sleep(0.00001)
    
    def __reset_visited(self):
        for col in range(self.__num_cols):
            for row in range(self.__num_rows):
                self.__cells[col][row].visited = False

    def __break_entrance_and_exit(self):
         self.__cells[0][0].has_top_wall = False
         self.__draw_cell(0,0)
         self.__cells[self.__num_cols - 1][self.__num_rows - 1].has_bottom_wall = False
         self.__draw_cell(self.__num_cols - 1, self.__num_rows - 1)
    
    def __break_walls_r(self, i, j):
        self.__cells[i][j].visited = True
        while True:
            next_index_list = []

            # determine which cell(s) to visit next
            # left
            if i > 0 and not self.__cells[i - 1][j].visited:
                next_index_list.append((i - 1, j))
            # right
            if i < self.__num_cols - 1 and not self.__cells[i + 1][j].visited:
                next_index_list.append((i + 1, j))
            # up
            if j > 0 and not self.__cells[i][j - 1].visited:
                next_index_list.append((i, j - 1))
            # down
            if j < self.__num_rows - 1 and not self.__cells[i][j + 1].visited:
                next_index_list.append((i, j + 1))

            # if there is nowhere to go from here
            # just break out
            if len(next_index_list) == 0:
                self.__draw_cell(i, j)
                return

            # randomly choose the next direction to go
            direction_index = random.randrange(len(next_index_list))
            next_index = next_index_list[direction_index]

            # knock out walls between this cell and the next cell(s)
            # right
            if next_index[0] == i + 1:
                self.__cells[i][j].has_right_wall = False
                self.__cells[i + 1][j].has_left_wall = False
            # left
            if next_index[0] == i - 1:
                self.__cells[i][j].has_left_wall = False
                self.__cells[i - 1][j].has_right_wall = False
            # down
            if next_index[1] == j + 1:
                self.__cells[i][j].has_bottom_wall = False
                self.__cells[i][j + 1].has_top_wall = False
            # up
            if next_index[1] == j - 1:
                self.__cells[i][j].has_top_wall = False
                self.__cells[i][j - 1].has_bottom_wall = False

            # recursively visit the next cell
            self.__break_walls_r(next_index[0], next_index[1])
    
    def __solve_r(self, i, j):
        self.__animate()
        self.__cells[i][j].visited = True
        if i == self.__num_cols - 1 and j == self.__num_rows -1:
            return True
        curr_cell = self.__cells[i][j]
        left_cell = self.__cells[i-1][j] if i > 0 else None
        bottom_cell = self.__cells[i][j+1] if j < self.__num_rows -1 else None
        right_cell = self.__cells[i+1][j] if i < self.__num_cols -1 else None
        top_cell = self.__cells[i][j-1] if j > 0 else None

        if left_cell and not curr_cell.has_left_wall and not left_cell.visited:
            curr_cell.draw_move(left_cell)
            if self.__solve_r(i-1,j):
                return True
            curr_cell.draw_move(left_cell, undo = True)
        if bottom_cell and not curr_cell.has_bottom_wall and not bottom_cell.visited:
            curr_cell.draw_move(bottom_cell)
            if self.__solve_r(i,j+1):
                return True
            curr_cell.draw_move(bottom_cell, undo = True)
        if right_cell and not curr_cell.has_right_wall and not right_cell.visited:
            curr_cell.draw_move(right_cell)
            if self.__solve_r(i+1,j):
                return True
            curr_cell.draw_move(right_cell, undo = True)
        if top_cell and not curr_cell.has_top_wall and not top_cell.visited:
            curr_cell.draw_move(top_cell)
            if self.__solve_r(i,j-1):
                return True
            curr_cell.draw_move(top_cell, undo = True)
        return False