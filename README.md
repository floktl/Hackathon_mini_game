# Robot Game

A minimal hackathon-style policy game where you control a robot to collect coins in a grid-based world.

## Overview

The robot game is a grid-based navigation challenge where your goal is to maximize the number of coins collected within a fixed number of steps. Modify the `policy.py` file to control the robot's behavior.

## Game Rules

- **Grid Size**: 11×11 cells
- **Max Steps**: 300 steps per game
- **Walls**: ~10% of cells are randomly placed walls (center is kept clear)
- **Coins**: One coin exists at a time. When collected, a new coin spawns randomly
- **Robot**: Starts at the center of the grid (5, 5)
- **Objective**: Collect as many coins as possible in 300 steps

## Project Structure

```
hackathon/
├── policy.py             # Your policy implementation (MODIFY THIS FILE)
├── visualize.py          # Game engine and visualizer
├── Makefile              # Convenience commands
└── README.md             # This file
```

## How to Play

### Run the Game

Using Make:
```bash
make run
```

## Your Task

**You may modify:**
- **`policy.py`** - Edit the `policy()` function and add helper functions as needed

The `policy()` function receives a `RobotGame` instance and must return a direction (UP, RIGHT, DOWN, or LEFT).

## The Policy Function

The `policy()` function in `policy.py` receives a `RobotGame` instance and must return a direction:
- `UP` (0)
- `RIGHT` (1)
- `DOWN` (2)
- `LEFT` (3)

### Available Game State

The `game` parameter has the following attributes:
- `game.grid[y][x]`: Grid cells (0=empty, 1=wall, 2=coin, 3=robot)
- `game.robot`: Current robot position (has `.x` and `.y` attributes)
- `game.coin`: Current coin position (has `.x` and `.y` attributes)
- `game.steps`: Current step count
- `game.coins`: Coins collected so far

### Helper Functions Available

The game object provides:
- `game.in_bounds(x, y)`: Check if coordinates are within grid
- `game.step_from(pt, direction)`: Calculate next position from a point and direction

You can also create your own helper functions in `policy.py` (like the example `is_safe()` function).

## Strategy Tips

1. **Greedy Approach**: The default implementation uses greedy pathfinding toward the coin
2. **Pathfinding**: Consider implementing A* or Dijkstra for optimal paths
3. **Wall Avoidance**: Always check if moves are safe before executing
4. **Multiple Coins**: Since coins respawn, optimize for overall movement efficiency, not just single-coin collection

## Scoring

Your score is the total number of coins collected in 300 steps.


## License

Hackathon project - feel free to modify and experiment!

