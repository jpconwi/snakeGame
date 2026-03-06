# config.py
import math
import os

# Screen dimensions (initial)
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
MIN_SCREEN_WIDTH = 600
MIN_SCREEN_HEIGHT = 400
CELL_SIZE = 30  # pixels per cell

# Calculate grid dimensions (will be updated when window resizes)
GRID_WIDTH = SCREEN_WIDTH // CELL_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // CELL_SIZE

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
GRAY = (128, 128, 128)
DARK_GREEN = (0, 150, 0)
LIGHT_GREEN = (0, 255, 0)

# Game settings
INITIAL_SPEED = 8  # Slower initial speed
SPEED_INCREMENT = 1  # Smaller increment for smoother progression
MAX_SPEED = 25
SPEED_PER_FOOD = 0.5  # Speed increase per food eaten

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Create sounds directory if it doesn't exist
SOUNDS_DIR = "sounds"
if not os.path.exists(SOUNDS_DIR):
    os.makedirs(SOUNDS_DIR)