# Conway's Game of Life - Python Simulation

## Description

Conway's Game of Life is a cellular automaton simulation created by British mathematician John Conway. This project is a Python-based implementation that simulates the evolution of cells on a two-dimensional grid.

The program creates a 10×10 grid containing live and dead cells. Each generation is calculated according to Conway's rules, where the state of every cell changes depending on the number of neighboring live cells.

The simulation runs in the console and displays the continuous evolution of the grid over multiple generations.

---

## Features

- Random generation of initial cell population.
- 10×10 grid-based simulation environment.
- Automatic calculation of neighboring cells.
- Implementation of Conway's Game of Life rules.
- Multiple generation simulation.
- Console visualization using Unicode symbols:
  - ○ → Dead Cell
  - ● → Live Cell
- Generation-by-generation display updates.
- Simple and beginner-friendly Python implementation.

---

## Game Rules

Each cell follows these rules:

### Dead Cell (○)
- A dead cell becomes alive if it has exactly **3 live neighbors**.

### Live Cell (●)
- A live cell survives if it has **2 or 3 live neighbors**.
- A live cell dies due to:
  - Underpopulation (less than 2 neighbors)
  - Overpopulation (more than 3 neighbors)

---

## Technologies Used

- **Python 3**
- Random Module
- Time Module
- OS Module

---

## Concepts Demonstrated

This project demonstrates:

- Two-dimensional lists (matrices)
- Functions and modular programming
- Conditional statements
- Loops
- Random number generation
- Grid traversal algorithms
- Simulation and state transition logic

---

👨‍💻 About Me

Muhammad Abdullah Haroon

I am a BSc Mechatronics and Control Engineering student at the
University of Engineering and Technology (UET), Lahore.

My interests include robotics, embedded systems, electronics, mechanical design, and programming. I enjoy building engineering projects that combine software and hardware to solve real-world problems.

Currently, I am developing my skills in:

Python Programming
Embedded Systems
Arduino & ESP32 Development
Robotics
CAD Design using SolidWorks
Electronics and Control Systems

This project is part of my journey to improve my programming skills and create practical engineering solutions.
