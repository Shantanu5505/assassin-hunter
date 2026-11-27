# A* Assassin – Pathfinding Game

A grid-based pathfinding game built with Python and Pygame. The project demonstrates the A* search algorithm in a visual environment with obstacles and targets.

## Features

- 20 × 20 grid-based play area
- A* pathfinding with a priority queue
- Manhattan-distance heuristic
- Randomly generated walls and enemy positions
- Multiple levels with increasing obstacle and enemy counts
- Visual representation of the search environment

## Technology

- Python
- Pygame
- `queue.PriorityQueue`
- Python `random` module

## Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/Shantanu5505/assassin-hunter.git
   cd assassin-hunter
   ```

2. Install Pygame:

   ```bash
   python -m pip install pygame
   ```

3. Run the game:

   ```bash
   python game.py
   ```

## Algorithm

A* evaluates candidate nodes using:

```text
f(n) = g(n) + h(n)
```

- `g(n)`: cost from the start node to the current node
- `h(n)`: estimated remaining cost to the goal (Manhattan distance)

## Possible Improvements

- Add clear in-game controls and a restart option
- Handle unreachable targets and edge cases
- Add screenshots or a short gameplay recording
- Add tests for pathfinding correctness

## Author

Shantanu Dhatrak · [GitHub](https://github.com/Shantanu5505)
