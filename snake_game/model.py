# model.py
import random
from config import GRID_WIDTH, GRID_HEIGHT, UP, DOWN, LEFT, RIGHT, SPEED_PER_FOOD


class SnakeModel:
    def __init__(self):
        self.reset_game()

    def reset_game(self):
        """Reset game state"""
        # Initialize snake in the middle
        center_x = GRID_WIDTH // 2
        center_y = GRID_HEIGHT // 2

        self.snake = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y)
        ]
        self.direction = RIGHT
        self.next_direction = RIGHT
        self.score = 0
        self.level = 1
        self.food = None
        self.game_over = False
        self.food_eaten = 0  # Track food eaten for speed progression
        self.speed_multiplier = 1.0
        self.generate_food()

    def generate_food(self):
        """Generate food at random position"""
        from spiral_algorithm import SpiralAlgorithm
        self.food = SpiralAlgorithm.get_spiral_food_position(self.snake)

        # If spiral algorithm fails, use random position
        if self.food is None:
            self.food = SpiralAlgorithm.get_random_food_position(self.snake)

        # If still no food (grid full), game over
        if self.food is None:
            self.game_over = True

    def move_snake(self):
        """Move snake based on player input"""
        if self.game_over:
            return False

        # Update direction (can't reverse)
        if (self.next_direction[0] * -1, self.next_direction[1] * -1) != self.direction:
            self.direction = self.next_direction

        # Calculate new head position based on current direction
        head = self.snake[0]
        dx, dy = self.direction
        new_head = (head[0] + dx, head[1] + dy)

        # Check for wall collision
        if (new_head[0] < 0 or new_head[0] >= GRID_WIDTH or
                new_head[1] < 0 or new_head[1] >= GRID_HEIGHT):
            self.game_over = True
            return False

        # Check for self collision
        if new_head in self.snake:
            self.game_over = True
            return False

        # Move snake
        self.snake.insert(0, new_head)

        # Check if food eaten
        if new_head == self.food:
            self.score += 10
            self.food_eaten += 1
            # Calculate speed multiplier based on food eaten
            self.speed_multiplier = 1.0 + (self.food_eaten * SPEED_PER_FOOD)

            if self.score % 50 == 0:  # Level up every 50 points
                self.level += 1
            self.generate_food()

            # Return True to indicate food was eaten (for sound effect)
            return True
        else:
            self.snake.pop()
            return False

    def change_direction(self, new_direction):
        """Set next direction (will be applied in next move)"""
        self.next_direction = new_direction

    def get_state(self):
        """Get current game state"""
        return {
            'snake': self.snake,
            'food': self.food,
            'score': self.score,
            'level': self.level,
            'game_over': self.game_over,
            'food_eaten': self.food_eaten,
            'speed_multiplier': self.speed_multiplier
        }

    def update_grid_size(self, new_width, new_height):
        """Update grid size when window resizes"""
        global GRID_WIDTH, GRID_HEIGHT
        GRID_WIDTH = new_width
        GRID_HEIGHT = new_height

        # Ensure snake stays within new bounds
        new_snake = []
        for x, y in self.snake:
            new_x = min(x, GRID_WIDTH - 1)
            new_y = min(y, GRID_HEIGHT - 1)
            new_snake.append((new_x, new_y))
        self.snake = new_snake

        # Ensure food is within bounds
        if self.food:
            self.food = (min(self.food[0], GRID_WIDTH - 1),
                         min(self.food[1], GRID_HEIGHT - 1))