# spiral_algorithm.py
import math
import random
from config import GRID_WIDTH, GRID_HEIGHT


class SpiralAlgorithm:
    """Implements spiral algorithm for food placement and visual effects"""

    @staticmethod
    def generate_spiral_positions(center_x=None, center_y=None):
        """
        Generate positions in a spiral pattern for visual effects
        """
        if center_x is None:
            center_x = GRID_WIDTH // 2
        if center_y is None:
            center_y = GRID_HEIGHT // 2

        positions = []
        max_radius = max(GRID_WIDTH, GRID_HEIGHT)

        for r in range(0, max_radius, 2):
            for angle in range(0, 360, 30):
                rad = math.radians(angle)
                x = center_x + int(r * math.cos(rad))
                y = center_y + int(r * math.sin(rad))

                if 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT:
                    if (x, y) not in positions:
                        positions.append((x, y))

        return positions

    @staticmethod
    def get_spiral_food_position(snake_body):
        """
        Generate food position using spiral algorithm
        Places food in a spiral pattern away from the snake
        """
        center_x, center_y = GRID_WIDTH // 2, GRID_HEIGHT // 2

        # Try positions in expanding spiral
        for radius in range(1, max(GRID_WIDTH, GRID_HEIGHT), 2):
            # Check 8 directions
            for angle in range(0, 360, 45):
                rad = math.radians(angle)
                x = center_x + int(radius * math.cos(rad))
                y = center_y + int(radius * math.sin(rad))

                # Check if position is valid and not occupied
                if (0 <= x < GRID_WIDTH and
                        0 <= y < GRID_HEIGHT and
                        (x, y) not in snake_body):
                    return (x, y)

        # Fallback to random position if spiral is full
        return SpiralAlgorithm.get_random_food_position(snake_body)

    @staticmethod
    def get_random_food_position(snake_body):
        """Fallback: generate random food position"""
        max_attempts = 1000
        for _ in range(max_attempts):
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in snake_body:
                return (x, y)
        return None

    @staticmethod
    def is_position_in_spiral_pattern(pos, center_x=None, center_y=None):
        """Check if a position follows spiral pattern (for visual effects)"""
        if center_x is None:
            center_x = GRID_WIDTH // 2
        if center_y is None:
            center_y = GRID_HEIGHT // 2

        dx = pos[0] - center_x
        dy = pos[1] - center_y
        distance = math.sqrt(dx ** 2 + dy ** 2)
        angle = math.atan2(dy, dx)

        # Check if point lies on logarithmic spiral
        expected_distance = 1 * math.exp(0.1 * angle)
        return abs(distance - expected_distance) < 2