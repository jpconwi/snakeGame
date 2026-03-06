# main.py
import pygame
import sys
from config import SCREEN_WIDTH, SCREEN_HEIGHT
from model import SnakeModel
from view import SnakeView
from controller import SnakeController


def main():
    """Main entry point"""
    # Initialize pygame
    pygame.init()

    # Create resizable window
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
    pygame.display.set_caption("Snake Game - Spiral Algorithm")

    # Create MVC components
    model = SnakeModel()
    view = SnakeView(screen)
    controller = SnakeController(model, view)

    # Run the game
    controller.run()


if __name__ == "__main__":
    main()