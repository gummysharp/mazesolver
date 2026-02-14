from graphics import Window, Line, Point
from tkinter import Tk, Canvas, BOTH

class Cell():
    def __init__(self, window:Window=None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__x2 = -1
        self.__y1 = -1
        self.__y2 = -1
        self.__win = window
        self.visited = False
    
    def draw(self, x1, y1, x2, y2):
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2
        if not self.__win:
            return
        left_wall = Line(Point(self.__x1, self.__y1), Point(self.__x1, self.__y2))
        top_wall = Line(Point(self.__x1, self.__y1), Point(self.__x2, self.__y1))
        right_wall = Line(Point(self.__x2, self.__y1), Point(self.__x2, self.__y2))
        bottom_wall = Line(Point(self.__x1,self.__y2), Point(self.__x2, self.__y2))

        self.__win.draw_line(left_wall, fill_colour="black" if self.has_left_wall else "white")
        self.__win.draw_line(top_wall, fill_colour="black" if self.has_top_wall else "white")
        self.__win.draw_line(right_wall, fill_colour="black" if self.has_right_wall else "white")
        self.__win.draw_line(bottom_wall, fill_colour="black" if self.has_bottom_wall else "white")
    
    def get_points(self):
        return Point(self.__x1, self.__y1), Point(self.__x2, self.__y2)
    
    def get_centre(self):
        p1, p2 = self.get_points()
        return p1 + ((p2-p1) // 2)

    def draw_move(self, to_cell:"Cell", undo=False):
        move = Line(self.get_centre(), to_cell.get_centre())
        self.__win.draw_line(move, "gray" if undo else "red")