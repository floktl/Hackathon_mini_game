"""
policy.py — Your policy implementation (MODIFY THIS FILE)
Rules:
- You may modify policy() and add helper functions here.
- Scoring is number of coins collected in MAX_STEPS.
"""

# Directions
UP = 0
RIGHT = 1
DOWN = 2
LEFT = 3


def is_safe(game, direction):
    """Check if a move is safe (not a wall, within bounds)."""
    n = game.step_from(game.robot, direction)
    if not game.in_bounds(n.x, n.y):
        return False
    if game.grid[n.y][n.x] == 1:  # WALL
        return False
    return True


def policy(game):
    """
    Bad AI: Inefficient policy that sometimes moves randomly and doesn't always
    take the optimal path. Still manages to collect some coins by eventually
    stumbling toward them.

    Args:
        game: RobotGame instance with current game state

    Returns:
        Direction (UP, RIGHT, DOWN, or LEFT)
    """
    r = game.robot
    c = game.coin

    # Use steps as pseudo-random seed for bad decisions
    pseudo_rng = game.steps * 37 + game.coins * 73

    # 30% chance to move randomly (bad decision making)
    if (pseudo_rng % 100) < 30:
        dirs = [UP, RIGHT, DOWN, LEFT]
        random_dir = dirs[pseudo_rng % 4]
        if is_safe(game, random_dir):
            return random_dir

    # Otherwise, move toward coin but with bad priority order
    # Instead of optimal ordering, prioritize based on steps mod 4
    # This creates inefficient zigzag patterns
    all_dirs = [UP, RIGHT, DOWN, LEFT]
    start_idx = game.steps % 4

    # Build a bad order starting from a rotated position
    order = []
    for i in range(4):
        order.append(all_dirs[(start_idx + i) % 4])

    # Sometimes prefer wrong directions first (bad pathfinding)
    dx = 1 if c.x > r.x else (-1 if c.x < r.x else 0)
    dy = 1 if c.y > r.y else (-1 if c.y < r.y else 0)

    # Only consider correct direction 60% of the time
    if (pseudo_rng % 100) < 60:
        # Try to move toward coin, but with wrong priority sometimes
        if dx > 0 and is_safe(game, RIGHT):
            return RIGHT
        if dy > 0 and is_safe(game, DOWN):
            return DOWN
        if dx < 0 and is_safe(game, LEFT):
            return LEFT
        if dy < 0 and is_safe(game, UP):
            return UP

    # Otherwise, just pick any safe direction from our bad order
    for d in order:
        if is_safe(game, d):
            return d

    # No safe move (surrounded) -> arbitrary
    return UP

