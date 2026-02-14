from graphics import Window, Line, Point
from cell import Cell
from maze import Maze
import sys

sys.setrecursionlimit(300000)

def main():
    win = Window(800, 600)
    mymaze = Maze(5,5,200,150,3,3,win,42)
    win.wait_for_close()

main()