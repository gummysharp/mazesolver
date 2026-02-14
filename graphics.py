from tkinter import Tk, BOTH, Canvas

class Point():
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __sub__(self, other:"Point"):
        return Point(self.x - other.x, self.y - other.y)
    
    def __add__(self, other:"Point"):
        return Point(self.x + other.x, self.y + other.y)
    
    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            return Point(self.x / other, self.y / other)
        else:
            return NotImplemented
    
    def __floordiv__(self, other):
        if isinstance(other, (int, float)):
            return Point(self.x // other, self.y // other)
        else:
            return NotImplemented
    
    def split(self):
        return self.x, self.y

class Line():
    def __init__(self, point1:Point, point2:Point):
        self.p1 = point1
        self.p2 = point2
    
    def draw(self, canvas:Canvas, fill_colour="red"):
        canvas.create_line(self.p1.x, self.p1.y, self.p2.x, self.p2.y, fill=fill_colour, width=2)

class Window:
    def __init__(self, width, height):
        self.__root = Tk()
        self.__root.title("Maze Solver")
        self.__canvas = Canvas(self.__root, bg="white", height=height, width=width)
        self.__canvas.pack(fill=BOTH, expand=1)
        self.__running = False
        self.__root.protocol("WM_DELETE_WINDOW", self.close)

    def redraw(self):
        self.__root.update_idletasks()
        self.__root.update()

    def draw_line(self, line:Line, fill_colour="blue"):
        line.draw(self.__canvas,fill_colour=fill_colour)

    def wait_for_close(self):
        self.__running = True
        while self.__running:
            self.redraw()
        print("window closed...")

    def close(self):
        self.__running = False