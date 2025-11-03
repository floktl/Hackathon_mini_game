#!/usr/bin/env python3
"""
Robot Game Visualizer
Visualizes the robot game step by step with a colorful terminal display.
"""

import sys
import time
from policy import policy, UP, RIGHT, DOWN, LEFT

# Constants
W = 11
H = 11
MAX_STEPS = 300

# Cell types
EMPTY = 0
WALL = 1
COIN = 2
ROBOT = 3


class Pt:
    """Point structure."""
    def __init__(self, x, y):
        self.x = x
        self.y = y


class RobotGame:
    """Python implementation of the robot game for visualization."""

    def __init__(self, seed=None):
        self.rng = seed if seed else 123456789
        self.grid = [[EMPTY for _ in range(W)] for _ in range(H)]
        self.robot = Pt(W // 2, H // 2)
        self.coin = Pt(0, 0)
        self.steps = 0
        self.coins = 0

        self._carve_walls()
        self._place_coin()

    def _xorshift32(self):
        """Xorshift32 RNG matching the C implementation."""
        x = self.rng
        x ^= x << 13
        x ^= x >> 17
        x ^= x << 5
        self.rng = x & 0xFFFFFFFF
        return self.rng

    def _rnd(self, n):
        """Random number in range [0, n)."""
        return self._xorshift32() % n

    def _carve_walls(self):
        """Place random walls (~10%), keeping center clear."""
        for y in range(H):
            for x in range(W):
                if x == W // 2 and y == H // 2:
                    self.grid[y][x] = EMPTY
                    continue
                r = self._rnd(100)
                self.grid[y][x] = WALL if r < 10 else EMPTY

    def _place_coin(self):
        """Place a coin at a random empty location."""
        for _ in range(10000):
            c = Pt(self._rnd(W), self._rnd(H))
            if self.grid[c.y][c.x] == EMPTY and not (c.x == self.robot.x and c.y == self.robot.y):
                self.grid[c.y][c.x] = COIN
                self.coin = c
                return

    def in_bounds(self, x, y):
        """Check if coordinates are within bounds."""
        return 0 <= x < W and 0 <= y < H

    def step_from(self, p, d):
        """Calculate next position from a point and direction."""
        if d == UP:
            return Pt(p.x, p.y - 1)
        elif d == RIGHT:
            return Pt(p.x + 1, p.y)
        elif d == DOWN:
            return Pt(p.x, p.y + 1)
        else:  # LEFT
            return Pt(p.x - 1, p.y)

    def step(self):
        """Execute one game step."""
        self.steps += 1

        # Get direction from policy
        d = policy(self)
        n = self.step_from(self.robot, d)

        # Check if move is valid
        if not self.in_bounds(n.x, n.y) or self.grid[n.y][n.x] == WALL:
            return False  # Blocked

        # Move robot
        old_x, old_y = self.robot.x, self.robot.y
        self.grid[old_y][old_x] = EMPTY
        self.robot = n

        # Check if collecting coin
        collected = self.grid[n.y][n.x] == COIN
        self.grid[n.y][n.x] = ROBOT

        if collected:
            self.coins += 1
            self._place_coin()

        return True

    def run(self, visualize=True, delay=0.1, max_steps=MAX_STEPS):
        """Run the game with visualization."""
        if visualize:
            self.print_grid()

        try:
            while self.steps < max_steps:
                self.step()
                if visualize:
                    print(f"\033[{H+2}A")  # Move cursor up
                    self.print_grid()
                    time.sleep(delay)
        except KeyboardInterrupt:
            # Let the interrupt propagate to main() for clean handling
            raise

        if visualize:
            print(f"\nFinal: steps={self.steps} coins={self.coins}\n")

        return self.coins

    def print_grid(self):
        """Print the grid with colors."""
        # Colors
        RESET = "\033[0m"
        WALL_COLOR = "\033[47m\033[30m"  # White background, black text
        COIN_COLOR = "\033[33m"  # Yellow
        ROBOT_COLOR = "\033[32m"  # Green
        EMPTY_COLOR = "\033[90m"  # Gray
        BOLD = "\033[1m"

        print(f"Step: {self.steps:3d} | Coins: {self.coins:3d} | RNG: {self.rng:10d}")
        print("─" * 40)

        for y in range(H):
            for x in range(W):
                cell = self.grid[y][x]
                if cell == WALL:
                    print(f"{WALL_COLOR}██{RESET}", end="")
                elif cell == COIN:
                    print(f"{COIN_COLOR}{BOLD}●{RESET} ", end="")
                elif cell == ROBOT:
                    print(f"{ROBOT_COLOR}{BOLD}R{RESET} ", end="")
                else:
                    print(f"{EMPTY_COLOR}·{RESET} ", end="")
            print()

        print("─" * 40)
        sys.stdout.flush()


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Visualize the robot game")
    parser.add_argument("--seed", type=int, default=None, help="Random seed")
    parser.add_argument("--delay", type=float, default=0.1, help="Delay between steps (seconds)")
    parser.add_argument("--steps", type=int, default=MAX_STEPS, help="Maximum steps")
    parser.add_argument("--no-vis", action="store_true", help="Disable visualization (just run)")
    args = parser.parse_args()

    game = RobotGame(seed=args.seed)

    if args.no_vis:
        coins = game.run(visualize=False, max_steps=args.steps)
        print(coins)
    else:
        # Clear screen and hide cursor
        print("\033[2J\033[?25l", end="")
        try:
            coins = game.run(visualize=True, delay=args.delay, max_steps=args.steps)
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\033[?25h", end="")  # Restore cursor
            print(f"\n\nInterrupted. Final: steps={game.steps} coins={game.coins}\n")
            sys.exit(0)
        finally:
            # Show cursor again
            print("\033[?25h", end="")


if __name__ == "__main__":
    main()
