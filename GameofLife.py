# ==============================================================================
# Project Title : Conway's Game of Life (Python Simulation)
# Author        : Muhammad Abdullah Haroon (2025-MC-01)
# Department    : Mechatronics and Control Engineering
# Institute     : University of Engineering and Technology (UET), Lahore
# Date          : 30 July 2026
# Description
# ------------------------------------------------------------------------------
# This project is a Python-based implementation of Conway's Game of Life, a
# cellular automaton simulation developed by mathematician John Conway.
#
# The program creates a 10x10 grid environment where cells evolve through
# multiple generations according to a set of predefined rules based on the
# number of neighboring live cells.
#
# Features include:
# - Random generation of initial live cell patterns.
# - Calculation of neighboring live cells for each grid position.
# - Automatic evolution of cells through successive generations.
# - Console-based visualization using Unicode symbols.
# - Real-time generation updates with display delays.
#
# Technologies Used:
# - Python 3
# - Random module
# - Time module
# - OS module
#
# This project demonstrates concepts of:
# - 2D lists and grid-based simulations.
# - Functions and modular programming.
# - Algorithm implementation.
# - State transition systems.
# ==============================================================================
import random,time,os
Grid = [['\u25CB' for i in range(10)] for j in range(10)]

def Display():
    print('-'*61)
    for row in Grid:
        for i,cell in enumerate(row):
            if(i == 0):
                print('|', end = '')
            print(f' {cell:>2}',end = '  |')
        print('\n'+'-'*61)
def Random():

    count = 0
    while count<24:
        d = random.randint(0,99)
        r = d//10
        c = d%10
        if(Grid[r][c] == '\u25CB'):
            Grid[r][c] = '\u25CF'
            count += 1
        else:
            continue
def CntNeigbour(i ,j):
    c = 0
    if(j-1 >= 0):
        if(Grid[i][j-1] == '\u25CF'):
            c += 1
    if(j+1 <= 9):
        if(Grid[i][j+1] == '\u25CF'):
            c += 1
    if(i-1>=0):
        if(Grid[i-1][j] == '\u25CF'):
            c += 1
    if( i+1 <=9):
        if(Grid[i+1][j] == '\u25CF'):
            c += 1
    if(i-1>=0 and j-1>=0):
        if(Grid[i-1][j-1] == '\u25CF'):
            c += 1
    if(i+1<=9 and j-1>=0):
        if(Grid[i+1][j-1] == '\u25CF'):
            c += 1
    if(i-1>=0 and j+1 <= 9):
        if(Grid[i-1][j+1] == '\u25CF'):
            c += 1
    if(i+1 <= 9 and j+1 <=9):
        if(Grid[i+1][j+1] == '\u25CF'):
            c += 1
    return c
def Generation(Grid):
    G = []
    for i in range(10):
        inner = []
        for j in range(10):
            if(Grid[i][j] == '\u25CB'):
                if CntNeigbour(i,j) == 3:
                    inner.append('\u25CF')
                else:
                    inner.append('\u25CB')
            if(Grid[i][j] == '\u25CF'):
                if(CntNeigbour(i,j) == 2 or CntNeigbour(i,j) == 3):
                    inner.append('\u25CF')
                else:
                    inner.append('\u25CB')
        G.append(inner)
        
    return G    
Display()
time.sleep(2)
os.system('cls')
Random()
print('After Random Delay')
Display()
time.sleep(2)
os.system('cls')
for i in range(1,21):
    Grid = Generation(Grid)
    print(f'After Generation-{i}')
    Display()
    if(i != 20):
        time.sleep(2)
        os.system('cls')

