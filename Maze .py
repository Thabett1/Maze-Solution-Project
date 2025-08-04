from tkinter import *
import threading
import time
import random
class Stack: 
    def __init__(self): 
        self.stack = [] 
    def is_empty(self): 
        return len(self.stack) == 0 
    def push(self, item): 
        self.stack.append(item) 
    def pop(self): 
        if self.is_empty(): 
            return "Stack is empty!" 
        return self.stack.pop() 
    def peek(self): 
        if self.is_empty(): 
            return "Stack is empty!" 
        return self.stack[-1] 
    def size(self): 
        return len(self.stack) 
    def display(self): 
        return self.stack
class tk():
    def __init__(self,root,maze):
        self.wind = root
        self.maze = maze
        self.list_lebl = [[""for _ in range(20)] for _ in range(11)]
        self.wind.title("Maze puzzle")
        self.wind.wm_state('zoomed')
        self.colar_1="#6f816d"
        self.colar_2="#214e35"
        self.colar_3="#331404"
        self.colar_4="#eed295"
        self.wind.config(bg=self.colar_1)  
        self.drawing_a_maze()
    def drawing_a_maze(self):
        for i in range(len(self.maze)):
            for x in range(len(self.maze[0])):
                if self.maze[i][x] == "S" or self.maze[i][x] == "E":
                    l = Label(self.wind,text=self.maze[i][x],bg=self.colar_2,bd=10, relief=RAISED)
                    l.place(x=170 +(70*x),y=40 +(70*i),width=70,height=70)
                    self.list_lebl[i][x]=l
                    continue
                elif self.maze[i][x] == "#":
                    l = Label(self.wind,text=" ",bg=self.colar_3,bd=10, relief=RAISED)
                    l.place(x=170 +(70*x),y=40 +(70*i),width=70,height=70)
                    self.list_lebl[i][x]=l
                    continue
                l = Label(self.wind,bg=self.colar_4,bd=5, relief=GROOVE)
                l.place(x=170 +(70*x),y=40 +(70*i),width=70,height=70)
                self.list_lebl[i][x]=l
    def update_label_add(self, stak):
        for i in stak[1:]:
            self.wind.after(0, lambda: self.list_lebl[i[0]][i[1]].config(bg="#6f816d"))
    def update_label_delete(self, stak):
        self.wind.after(0, lambda: self.list_lebl[stak[0]][stak[1]].config(bg=self.colar_4))
def dfs(maze,windo):
    stak1=Stack()
    Starting_point = (0,1)
    end_point = (9,17)
    rows = len(maze)
    cols = len(maze[0])
    stak1.push(Starting_point)
    visited = {Starting_point}
    while True:
        row , col = stak1.peek()
        if (row ,col) == end_point :
            windo.update_label_add(stak1.display())
            return 
        next = {
            (row, col + 1), 
            (row, col - 1), 
            (row + 1, col), 
            (row - 1, col) 
        }
        before = stak1.peek()
        list_next = list(next-visited)
        while list_next:
            next_row,next_col = random.choices(list(next-visited))[0]
            if 0 <= next_row < rows and 0 <= next_col < cols and maze[next_row][next_col] != '#' and (next_row, next_col) not in visited:
                visited.add((next_row, next_col))
                stak1.push((next_row, next_col))
                windo.update_label_add(stak1.display())
                list_next.remove((next_row,next_col))
                time.sleep(0.1)
                break
            if (next_row,next_col) in list_next:
                list_next.remove((next_row,next_col))
        if before == stak1.peek():
            windo.update_label_delete(stak1.pop())
            time.sleep(0.1)
maze= [ 
    ['#','S', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#'],
    ['#',' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', '#'],
    ['#',' ', '#', '#', '#', ' ', '#', ' ', '#', '#', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#'],
    ['#',' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', '#', '#', ' ', '#', '#', '#', ' ', '#'],
    ['#',' ', '#', '#', '#', '#', '#', '#', '#', ' ', '#', ' ', '#', ' ', ' ', ' ', '#', ' ', '#'],
    ['#',' ', ' ', ' ', '#', ' ', ' ', ' ', '#', ' ', ' ', ' ', '#', '#', '#', '#', '#', ' ', '#'],
    ['#',' ', '#', ' ', ' ', ' ', '#', '#', '#', ' ', '#', ' ', ' ', '#', ' ', ' ', ' ', ' ', '#'],
    ['#',' ', '#', '#', '#', '#', '#', ' ', ' ', ' ', '#', '#', '#', '#', ' ', '#', '#', '#', '#'],
    ['#',' ', ' ', ' ', ' ', ' ', ' ', ' ', '#', ' ', ' ', '#', ' ', ' ', ' ', ' ', ' ', ' ', '#'],
    ['#','#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', '#', 'E', '#']
]
root = Tk()
windo = tk(root,maze)
thread = threading.Thread(target=dfs, args=(maze,windo,))
thread.start()
root.mainloop()