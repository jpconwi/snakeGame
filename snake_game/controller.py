# controller.py
import pygame
import sys
from config import UP, DOWN, LEFT, RIGHT, INITIAL_SPEED, MAX_SPEED, CELL_SIZE
from database import Database
from audio_manager import AudioManager


class SnakeController:
    def __init__(self, model, view):
        self.model = model
        self.view = view
        self.db = Database()
        self.audio = AudioManager()
        self.running = True
        self.game_started = False
        self.base_speed = INITIAL_SPEED
        self.player_name = "Player"
        self.volume = 0.3  # Match audio manager default
        self.volume_notification_timer = 0
        self.audio.set_volume(self.volume)

        # Start menu music
        self.audio.play_music('menu')
        print("Game started - Press SPACE to play, +/- to adjust volume, M to mute")

    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event)

            elif event.type == pygame.VIDEORESIZE:
                # Handle window resize
                self.handle_resize(event)

    def handle_keydown(self, event):
        """Handle key press events"""
        if event.key == pygame.K_PLUS or event.key == pygame.K_EQUALS:
            self.volume = min(0.5, self.volume + 0.05)  # Max 50% for comfort
            self.audio.set_volume(self.volume)
            self.show_volume_notification()
            print(f"🔊 Volume: {int(self.volume * 100)}%")

        elif event.key == pygame.K_MINUS:
            self.volume = max(0.05, self.volume - 0.05)  # Min 5%
            self.audio.set_volume(self.volume)
            self.show_volume_notification()
            print(f"🔊 Volume: {int(self.volume * 100)}%")

        elif event.key == pygame.K_m:
            self.audio.toggle_mute()
            self.show_volume_notification()

        elif not self.game_started:
            if event.key == pygame.K_SPACE:
                self.start_game()
            elif event.key == pygame.K_ESCAPE:
                self.running = False

        elif self.model.game_over:
            if event.key == pygame.K_SPACE:
                self.restart_game()
            elif event.key == pygame.K_ESCAPE:
                self.running = False

        else:
            self.handle_direction_keys(event)

    def handle_direction_keys(self, event):
        """Handle direction key presses"""
        if event.key == pygame.K_UP:
            self.model.change_direction(UP)
        elif event.key == pygame.K_DOWN:
            self.model.change_direction(DOWN)
        elif event.key == pygame.K_LEFT:
            self.model.change_direction(LEFT)
        elif event.key == pygame.K_RIGHT:
            self.model.change_direction(RIGHT)

    def handle_resize(self, event):
        """Handle window resize event"""
        # Update screen size
        new_width = max(event.w, 600)
        new_height = max(event.h, 400)
        self.view.screen = pygame.display.set_mode((new_width, new_height), pygame.RESIZABLE)

        # Update grid dimensions in model
        from config import CELL_SIZE
        new_grid_width = new_width // CELL_SIZE
        new_grid_height = new_height // CELL_SIZE

        # Update global config
        import config
        config.GRID_WIDTH = new_grid_width
        config.GRID_HEIGHT = new_grid_height

        # Update model
        self.model.update_grid_size(new_grid_width, new_grid_height)

    def start_game(self):
        """Start a new game"""
        self.game_started = True
        self.model.reset_game()
        self.audio.stop_music()
        self.audio.play_music('game')
        print("Game started! Use arrow keys to move")

    def restart_game(self):
        """Restart game after game over"""
        self.save_score()
        self.model.reset_game()
        self.base_speed = INITIAL_SPEED

    def save_score(self):
        """Save current score to database"""
        self.db.save_score(
            self.player_name,
            self.model.score,
            self.model.level,
            "logarithmic_spiral"
        )
        print(f"Score saved: {self.model.score}")

    def calculate_speed(self):
        """Calculate current game speed based on food eaten"""
        return min(self.base_speed * self.model.speed_multiplier, MAX_SPEED)

    def show_volume_notification(self):
        """Show volume notification"""
        self.volume_notification_timer = 60  # Show for about 1 second at 60fps
        if hasattr(self.view, 'show_volume'):
            self.view.show_volume(self.volume, self.volume_notification_timer)

    def run(self):
        """Main game loop"""
        # Make window resizable
        pygame.display.set_mode((self.view.screen.get_width(),
                                 self.view.screen.get_height()),
                                pygame.RESIZABLE)

        while self.running:
            self.handle_events()

            food_eaten = False
            if self.game_started and not self.model.game_over:
                food_eaten = self.model.move_snake()
                if food_eaten:
                    self.audio.play_eat_sound()

            # Get high scores for display
            high_scores = self.db.get_high_scores(5)

            # Update view
            if not self.game_started:
                self.view.draw_start_screen()
                self.view.draw_high_scores(high_scores)
                self.view.draw_volume_indicator(self.volume)
                pygame.display.flip()
            else:
                self.view.update(self.model.get_state(), high_scores, self.volume)

                if self.model.game_over:
                    self.view.draw_game_over(self.model.score)
                    pygame.display.flip()
                    # Switch back to menu music
                    self.audio.stop_music()
                    self.audio.play_music('menu')
                    self.game_started = False
                    print("Game Over! Press SPACE to play again")

            # Update volume notification timer
            if self.volume_notification_timer > 0:
                self.volume_notification_timer -= 1

            # Calculate speed based on food eaten
            current_speed = self.calculate_speed()
            self.view.clock.tick(current_speed)

        self.audio.stop_music()
        pygame.quit()
        sys.exit()