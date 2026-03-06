# view.py
import pygame
import math
from config import *


class SnakeView:
    # Add to SnakeView class in view.py
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
        self.large_font = pygame.font.Font(None, 72)
        self.clock = pygame.time.Clock()
        self.show_fps = True
        self.volume_notification = None
        self.volume_notification_timer = 0

    def show_volume(self, volume, duration=60):
        """Show volume notification"""
        self.volume_notification = volume
        self.volume_notification_timer = duration

    def draw_volume_notification(self):
        """Draw volume notification if active"""
        if self.volume_notification_timer > 0 and self.volume_notification is not None:
            # Create semi-transparent overlay
            width, height = self.screen.get_size()

            # Draw background
            s = pygame.Surface((200, 60))
            s.set_alpha(180)
            s.fill((50, 50, 50))
            self.screen.blit(s, (width // 2 - 100, height // 2 - 30))

            # Draw volume text
            vol_text = self.font.render(f"Volume: {int(self.volume_notification * 100)}%", True, WHITE)
            vol_rect = vol_text.get_rect(center=(width // 2, height // 2 - 15))
            self.screen.blit(vol_text, vol_rect)

            # Draw volume bar
            bar_width = 150
            bar_height = 10
            bar_x = width // 2 - bar_width // 2
            bar_y = height // 2 + 5

            # Background bar
            pygame.draw.rect(self.screen, (100, 100, 100),
                             (bar_x, bar_y, bar_width, bar_height))

            # Volume level bar
            fill_width = int(bar_width * self.volume_notification)
            if fill_width > 0:
                color = (100, 255, 100) if self.volume_notification > 0 else (100, 100, 100)
                pygame.draw.rect(self.screen, color,
                                 (bar_x, bar_y, fill_width, bar_height))

            self.volume_notification_timer -= 1

    def draw_grid(self):
        """Draw grid lines"""
        width, height = self.screen.get_size()
        cell_size = CELL_SIZE

        for x in range(0, width, cell_size):
            pygame.draw.line(self.screen, GRAY, (x, 0), (x, height), 1)
        for y in range(0, height, cell_size):
            pygame.draw.line(self.screen, GRAY, (0, y), (width, y), 1)

    def draw_snake(self, snake):
        """Draw snake with gradient colors and resize based on window size"""
        cell_size = CELL_SIZE

        for i, segment in enumerate(snake):
            x, y = segment
            rect = pygame.Rect(x * cell_size + 2, y * cell_size + 2,
                               cell_size - 4, cell_size - 4)

            # Gradient from head (dark green) to tail (light green)
            color_intensity = 255 - (i * 20)
            if color_intensity < 100:
                color_intensity = 100

            if i == 0:  # Head
                pygame.draw.rect(self.screen, (0, color_intensity, 0), rect)
                # Draw eyes (size relative to cell size)
                eye_size = max(2, cell_size // 8)
                eye1 = (x * cell_size + cell_size // 3, y * cell_size + cell_size // 3)
                eye2 = (x * cell_size + 2 * cell_size // 3, y * cell_size + cell_size // 3)
                pygame.draw.circle(self.screen, WHITE, eye1, eye_size)
                pygame.draw.circle(self.screen, WHITE, eye2, eye_size)
            else:  # Body
                pygame.draw.rect(self.screen, (0, color_intensity, 0), rect)

    def draw_food(self, food):
        """Draw food with spiral pattern indicator"""
        if food:
            x, y = food
            cell_size = CELL_SIZE
            center = (x * cell_size + cell_size // 2,
                      y * cell_size + cell_size // 2)

            # Draw spiral pattern around food
            for i in range(3):
                radius = cell_size // 6 + i * (cell_size // 10)
                pygame.draw.circle(self.screen, ORANGE, center, radius, 1)

            # Draw food (size relative to cell)
            food_radius = cell_size // 2 - 2
            pygame.draw.circle(self.screen, RED, center, food_radius)

    def draw_info(self, score, level, speed_multiplier):
        """Draw game information"""
        width, height = self.screen.get_size()

        score_text = self.font.render(f"Score: {score}", True, WHITE)
        level_text = self.font.render(f"Level: {level}", True, WHITE)
        speed_text = self.small_font.render(f"Speed: {speed_multiplier:.1f}x", True, YELLOW)

        self.screen.blit(score_text, (10, 10))
        self.screen.blit(level_text, (10, 50))
        self.screen.blit(speed_text, (10, 90))

        # Draw spiral indicator
        spiral_text = self.small_font.render("Spiral Mode", True, YELLOW)
        spiral_rect = spiral_text.get_rect(topright=(width - 10, 10))
        self.screen.blit(spiral_text, spiral_rect)

        # Draw FPS if enabled
        if self.show_fps:
            fps = int(self.clock.get_fps())
            fps_text = self.small_font.render(f"FPS: {fps}", True, GREEN)
            fps_rect = fps_text.get_rect(bottomright=(width - 10, height - 10))
            self.screen.blit(fps_text, fps_rect)

        # Draw resize hint
        resize_text = self.small_font.render("Drag window corners to resize", True, GRAY)
        resize_rect = resize_text.get_rect(bottomleft=(10, height - 10))
        self.screen.blit(resize_text, resize_rect)

    def draw_game_over(self, score):
        """Draw game over screen"""
        width, height = self.screen.get_size()

        overlay = pygame.Surface((width, height))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))

        game_over_text = self.large_font.render("GAME OVER", True, RED)
        score_text = self.font.render(f"Final Score: {score}", True, WHITE)
        restart_text = self.small_font.render("Press SPACE to restart or ESC to quit", True, WHITE)

        text_rect = game_over_text.get_rect(center=(width // 2, height // 2 - 50))
        score_rect = score_text.get_rect(center=(width // 2, height // 2))
        restart_rect = restart_text.get_rect(center=(width // 2, height // 2 + 50))

        self.screen.blit(game_over_text, text_rect)
        self.screen.blit(score_text, score_rect)
        self.screen.blit(restart_text, restart_rect)

    def draw_start_screen(self):
        """Draw start screen"""
        width, height = self.screen.get_size()
        self.screen.fill(BLACK)

        title_text = self.large_font.render("SNAKE GAME", True, GREEN)
        subtitle_text = self.font.render("SPIRAL MODE", True, YELLOW)
        controls_text = self.small_font.render("Use arrow keys to move", True, WHITE)
        speed_text = self.small_font.render("Speed increases with each food eaten", True, ORANGE)
        start_text = self.font.render("Press SPACE to start", True, WHITE)
        resize_text = self.small_font.render("Window is resizable - drag corners", True, GRAY)

        title_rect = title_text.get_rect(center=(width // 2, height // 2 - 120))
        subtitle_rect = subtitle_text.get_rect(center=(width // 2, height // 2 - 70))
        controls_rect = controls_text.get_rect(center=(width // 2, height // 2))
        speed_rect = speed_text.get_rect(center=(width // 2, height // 2 + 30))
        start_rect = start_text.get_rect(center=(width // 2, height // 2 + 100))
        resize_rect = resize_text.get_rect(center=(width // 2, height // 2 + 150))

        self.screen.blit(title_text, title_rect)
        self.screen.blit(subtitle_text, subtitle_rect)
        self.screen.blit(controls_text, controls_rect)
        self.screen.blit(speed_text, speed_rect)
        self.screen.blit(start_text, start_rect)
        self.screen.blit(resize_text, resize_rect)

        # Draw spiral pattern preview
        self.draw_spiral_preview()

    def draw_spiral_preview(self):
        """Draw spiral pattern preview on start screen"""
        width, height = self.screen.get_size()
        center_x = width // 2
        center_y = height // 2 + 200

        points = []
        for angle in range(0, 720, 10):
            rad = math.radians(angle)
            r = angle * 0.5
            x = center_x + r * math.cos(rad)
            y = center_y + r * math.sin(rad)
            points.append((x, y))

        if len(points) > 1:
            pygame.draw.lines(self.screen, GREEN, False, points, 2)

    def draw_high_scores(self, scores):
        """Draw high scores"""
        if scores:
            width, height = self.screen.get_size()
            y_offset = height - 250
            title = self.small_font.render("High Scores:", True, YELLOW)
            self.screen.blit(title, (10, y_offset))

            for i, score in enumerate(scores[:5]):
                score_text = self.small_font.render(
                    f"{i + 1}. {score[0]}: {score[1]} (Level {score[2]})",
                    True, WHITE
                )
                self.screen.blit(score_text, (10, y_offset + 30 + i * 25))

    def draw_volume_indicator(self, volume):
        """Draw volume indicator"""
        width, height = self.screen.get_size()
        vol_text = self.small_font.render(f"Volume: {int(volume * 100)}%", True, BLUE)
        vol_rect = vol_text.get_rect(topright=(width - 10, 50))
        self.screen.blit(vol_text, vol_rect)

    def update(self, game_state, scores=None, volume=None):
        """Update the display"""
        width, height = self.screen.get_size()
        self.screen.fill(BLACK)
        self.draw_grid()

        if game_state['snake'] and game_state['food']:
            self.draw_snake(game_state['snake'])
            self.draw_food(game_state['food'])
            self.draw_info(game_state['score'], game_state['level'], game_state['speed_multiplier'])

        if scores:
            self.draw_high_scores(scores)

        if volume is not None:
            self.draw_volume_indicator(volume)

        pygame.display.flip()