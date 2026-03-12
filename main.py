"""
Main game loop for Gesture-Controlled Fruit Ninja
Uses Pygame for rendering, OpenCV for webcam, and MediaPipe for hand tracking
"""

import cv2
import pygame
import sys
import time
from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, WHITE, BLACK, RED, GREEN, BLUE,
    YELLOW, ORANGE, PURPLE, GRAY, LIGHT_GRAY, DIFFICULTY_LEVELS
)
from hand_tracking import HandTracker
from fruit import Fruit, FruitSpawner, FruitType
from collision_detection import CollisionDetector
from game_logic import GameManager


class FruitNinjaGame:
    """Main game class"""
    
    def __init__(self):
        """Initialize the game"""
        # Pygame setup
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Gesture-Controlled Fruit Ninja")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 72)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
        self.font_tiny = pygame.font.Font(None, 24)
        
        # Game components
        self.hand_tracker = HandTracker()
        self.fruit_spawner = FruitSpawner(SCREEN_WIDTH, SCREEN_HEIGHT)
        self.collision_detector = CollisionDetector()
        self.game_manager = None
        
        # Game state
        self.fruits = []
        self.game_running = True
        self.game_state = None
        self.difficulty = "medium"
        self.show_menu = True
        self.show_game_over = False
        
        # Webcam setup
        self.cap = cv2.VideoCapture(0)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, SCREEN_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, SCREEN_HEIGHT)
        
        # Webcam frame
        self.webcam_frame = None
        self.fingertip = None
        self.hand_detected = False
        
        # FPS tracking
        self.frame_count = 0
        self.fps_timer = time.time()
        self.current_fps = 0
    
    def start_new_game(self, difficulty="medium"):
        """
        Start a new game
        
        Args:
            difficulty: Game difficulty level
        """
        self.difficulty = difficulty
        spawn_rate = DIFFICULTY_LEVELS[difficulty]["spawn_rate"]
        
        self.game_manager = GameManager(SCREEN_WIDTH, SCREEN_HEIGHT, spawn_rate)
        self.game_state = self.game_manager.get_game_state()
        self.game_state.set_difficulty(difficulty)
        self.game_state.start_game()
        
        self.fruits = []
        self.show_menu = False
        self.show_game_over = False
        self.hand_tracker.clear_trail()
    
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game_running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.show_game_over or not self.show_menu:
                        self.show_menu = True
                        self.show_game_over = False
                    else:
                        self.game_running = False
                elif event.key == pygame.K_1:
                    if self.show_menu:
                        self.start_new_game("easy")
                elif event.key == pygame.K_2:
                    if self.show_menu:
                        self.start_new_game("medium")
                elif event.key == pygame.K_3:
                    if self.show_menu:
                        self.start_new_game("hard")
                elif event.key == pygame.K_SPACE:
                    if self.show_game_over:
                        self.show_menu = True
                        self.show_game_over = False
    
    def update_webcam(self):
        """Update webcam frame and hand tracking"""
        ret, frame = self.cap.read()
        
        if not ret:
            print("Error: Failed to read from webcam")
            return False
        
        # Process frame for hand tracking
        annotated_frame, self.fingertip, self.hand_detected = self.hand_tracker.process_frame(frame)
        
        # Convert BGR to RGB for Pygame
        self.webcam_frame = cv2.cvtColor(annotated_frame, cv2.COLOR_BGR2RGB)
        self.webcam_frame = cv2.transpose(self.webcam_frame)
        self.webcam_frame = pygame.surfarray.make_surface(self.webcam_frame)
        
        return True
    
    def update_game(self, dt):
        """Update game logic"""
        if not self.game_state or not self.game_state.game_started:
            return
        
        # Update game
        self.game_manager.update(
            dt,
            self.fruits,
            self.collision_detector,
            self.fruit_spawner
        )
        
        # Check collisions with hand trail
        if self.hand_detected and self.fingertip:
            trail = self.hand_tracker.get_trail()
            hit_fruits = self.collision_detector.check_collision(trail, self.fruits)
            
            for fruit in hit_fruits:
                self.game_manager.on_fruit_sliced(fruit)
        
        # Check if game is over
        if self.game_state.is_game_over():
            self.show_game_over = True
    
    def draw_game(self):
        """Draw the game"""
        # Draw webcam frame
        if self.webcam_frame:
            self.screen.blit(self.webcam_frame, (0, 0))
        else:
            self.screen.fill(BLACK)
        
        if not self.game_state or not self.game_state.game_started:
            return
        
        # Draw fruits
        for fruit in self.fruits:
            pos = fruit.get_position()
            radius = fruit.get_radius()
            color = fruit.color
            
            # Draw fruit circle
            pygame.draw.circle(self.screen, color, pos, radius)
            
            # Draw outline
            if fruit.is_sliced():
                pygame.draw.circle(self.screen, YELLOW, pos, radius, 3)
            else:
                pygame.draw.circle(self.screen, WHITE, pos, radius, 2)
            
            # Draw particles
            for particle in fruit.get_particles():
                p_x = int(particle['x'])
                p_y = int(particle['y'])
                alpha = int(255 * (particle['life'] / particle['max_life']))
                size = max(1, int(2 * (particle['life'] / particle['max_life'])))
                pygame.draw.circle(self.screen, color, (p_x, p_y), size)
        
        # Draw score popups
        for popup in self.game_manager.get_score_popups():
            alpha = int(255 * (popup['life'] / popup['max_life']))
            text = self.font_small.render(popup['text'], True, YELLOW)
            # Simple transparency simulation by adjusting position
            self.screen.blit(text, (int(popup['x'] - text.get_width() / 2), int(popup['y'])))
        
        # Draw HUD
        self.draw_hud()
    
    def draw_hud(self):
        """Draw heads-up display"""
        if not self.game_state:
            return
        
        stats = self.game_state.get_stats()
        
        # Score
        score_text = self.font_medium.render(f"Score: {stats['score']}", True, YELLOW)
        self.screen.blit(score_text, (20, 20))
        
        # Lives
        lives_text = self.font_medium.render(f"Lives: {stats['lives']}", True, RED)
        self.screen.blit(lives_text, (20, 70))
        
        # Combo
        if stats['combo'] > 1:
            combo_text = self.font_medium.render(f"Combo: x{stats['combo']}", True, ORANGE)
            self.screen.blit(combo_text, (SCREEN_WIDTH - 300, 20))
        
        # Timer
        timer_text = self.font_small.render(f"Time: {stats['elapsed_time']}s", True, WHITE)
        self.screen.blit(timer_text, (SCREEN_WIDTH - 300, 70))
        
        # Difficulty indicator
        diff_colors = {"easy": GREEN, "medium": YELLOW, "hard": RED}
        diff_text = self.font_tiny.render(f"Difficulty: {stats['difficulty'].upper()}", True, 
                                         diff_colors.get(stats['difficulty'], WHITE))
        self.screen.blit(diff_text, (20, SCREEN_HEIGHT - 40))
        
        # Hand detection indicator
        if self.hand_detected:
            hand_text = self.font_tiny.render("✓ Hand Detected", True, GREEN)
        else:
            hand_text = self.font_tiny.render("✗ No Hand", True, RED)
        self.screen.blit(hand_text, (SCREEN_WIDTH - 250, SCREEN_HEIGHT - 40))
    
    def draw_menu(self):
        """Draw main menu"""
        self.screen.fill((20, 20, 40))
        
        # Title
        title = self.font_large.render("FRUIT NINJA", True, YELLOW)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)
        
        subtitle = self.font_small.render("Gesture-Controlled", True, LIGHT_GRAY)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 180))
        self.screen.blit(subtitle, subtitle_rect)
        
        # Instructions
        instr_font = self.font_small
        instructions = [
            "Select Difficulty:",
            "",
            "1 - Easy",
            "2 - Medium",
            "3 - Hard",
            "",
            "Use your hand to slice fruits!",
            "Avoid bombs!",
            "ESC to quit"
        ]
        
        y = 280
        for instruction in instructions:
            if instruction:
                color = WHITE if instruction.startswith("1") or instruction.startswith("2") or instruction.startswith("3") else LIGHT_GRAY
                text = instr_font.render(instruction, True, color)
            else:
                text = instr_font.render("", True, WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y))
            self.screen.blit(text, text_rect)
            y += 50
    
    def draw_game_over(self):
        """Draw game over screen"""
        if not self.game_state:
            return
        
        # Overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        # Game Over text
        game_over_text = self.font_large.render("GAME OVER", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        self.screen.blit(game_over_text, game_over_rect)
        
        # Stats
        stats = self.game_state.get_stats()
        stats_texts = [
            f"Final Score: {stats['score']}",
            f"Fruits Sliced: {stats['fruits_sliced']}",
            f"Bombs Hit: {stats['bombs_hit']}",
            f"Time: {stats['elapsed_time']}s",
            f"Difficulty: {stats['difficulty'].upper()}",
            "",
            "Press SPACE to return to menu",
            "or ESC to quit"
        ]
        
        y = 300
        for text in stats_texts:
            if text:
                color = YELLOW if text.startswith("Final") else WHITE
                rendered = self.font_small.render(text, True, color)
            else:
                rendered = self.font_small.render("", True, WHITE)
            text_rect = rendered.get_rect(center=(SCREEN_WIDTH // 2, y))
            self.screen.blit(rendered, text_rect)
            y += 50
    
    def run(self):
        """Main game loop"""
        running = True
        
        while running and self.game_running:
            dt = self.clock.tick(FPS) / 1000.0  # Delta time in seconds
            
            # Update FPS
            self.frame_count += 1
            current_time = time.time()
            if current_time - self.fps_timer > 1.0:
                self.current_fps = self.frame_count
                self.frame_count = 0
                self.fps_timer = current_time
            
            # Handle events
            self.handle_events()
            
            # Update webcam
            if not self.update_webcam():
                break
            
            # Update game if playing
            if not self.show_menu and not self.show_game_over:
                self.update_game(dt)
            
            # Draw
            if self.show_menu:
                self.draw_menu()
            elif self.show_game_over:
                self.draw_game()
                self.draw_game_over()
            else:
                self.draw_game()
            
            # Draw FPS (optional)
            fps_text = self.font_tiny.render(f"FPS: {self.current_fps}", True, GREEN)
            self.screen.blit(fps_text, (SCREEN_WIDTH - 150, 20))
            
            # Update display
            pygame.display.flip()
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        self.cap.release()
        self.hand_tracker.release()
        pygame.quit()
        cv2.destroyAllWindows()


def main():
    """Entry point"""
    try:
        game = FruitNinjaGame()
        game.run()
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
