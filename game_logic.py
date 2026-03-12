"""
Game logic module
Handles game state, scoring, lives, and game mechanics
"""

import time
from config import (
    INITIAL_LIVES, COMBO_THRESHOLD, COMBO_MULTIPLIER,
    SCORE_PER_FRUIT, PERFECT_FRUIT_BONUS
)
from fruit import FruitType


class GameState:
    """Manages the overall game state"""
    
    def __init__(self):
        """Initialize game state"""
        self.score = 0
        self.lives = INITIAL_LIVES
        self.combo_count = 0
        self.combo_timer = 0
        self.game_over = False
        self.game_started = False
        self.elapsed_time = 0
        self.difficulty = "medium"
        self.last_slice_time = 0
        self.fruits_sliced_total = 0
        self.bombs_hit = 0
    
    def reset(self):
        """Reset game state for a new game"""
        self.score = 0
        self.lives = INITIAL_LIVES
        self.combo_count = 0
        self.combo_timer = 0
        self.game_over = False
        self.game_started = False
        self.elapsed_time = 0
        self.last_slice_time = 0
        self.fruits_sliced_total = 0
        self.bombs_hit = 0
    
    def start_game(self):
        """Start the game"""
        self.game_started = True
        self.game_over = False
    
    def set_difficulty(self, difficulty):
        """
        Set game difficulty
        
        Args:
            difficulty: "easy", "medium", or "hard"
        """
        self.difficulty = difficulty
    
    def update(self, dt):
        """
        Update game state
        
        Args:
            dt: Delta time since last update
        """
        if self.game_started and not self.game_over:
            self.elapsed_time += dt
            
            # Update combo timer
            if self.combo_count > 0:
                self.combo_timer -= dt
                if self.combo_timer <= 0:
                    self.combo_count = 0
                    self.combo_timer = 0
    
    def on_fruit_sliced(self, fruit):
        """
        Handle fruit being sliced
        
        Args:
            fruit: The Fruit object that was sliced
        """
        current_time = time.time()
        time_since_last_slice = current_time - self.last_slice_time
        
        # Check if combo continues
        if time_since_last_slice < COMBO_THRESHOLD and self.combo_count > 0:
            self.combo_count += 1
        else:
            self.combo_count = 1
        
        self.last_slice_time = current_time
        self.combo_timer = COMBO_THRESHOLD
        
        # Calculate score
        base_score = fruit.get_score_value()
        
        if fruit.fruit_type == FruitType.BOMB:
            self.lives -= 1
            self.bombs_hit += 1
            score_gained = base_score
        else:
            # Apply combo multiplier
            combo_multiplier = 1 + (self.combo_count - 1) * (COMBO_MULTIPLIER - 1)
            score_gained = int(base_score * combo_multiplier)
            self.fruits_sliced_total += 1
        
        self.score += score_gained
        
        return score_gained
    
    def on_fruit_missed(self):
        """Handle a fruit being missed"""
        self.lives -= 1
        self.combo_count = 0
        self.combo_timer = 0
    
    def is_game_over(self):
        """Check if game is over"""
        return self.lives <= 0
    
    def end_game(self):
        """End the game"""
        self.game_over = True
        self.game_started = False
    
    def get_score(self):
        """Get current score"""
        return self.score
    
    def get_lives(self):
        """Get remaining lives"""
        return self.lives
    
    def get_combo(self):
        """Get current combo count"""
        return self.combo_count
    
    def get_elapsed_time(self):
        """Get elapsed time in seconds"""
        return int(self.elapsed_time)
    
    def get_difficulty(self):
        """Get current difficulty"""
        return self.difficulty
    
    def get_stats(self):
        """Get game statistics"""
        return {
            'score': self.score,
            'lives': self.lives,
            'combo': self.combo_count,
            'elapsed_time': self.get_elapsed_time(),
            'fruits_sliced': self.fruits_sliced_total,
            'bombs_hit': self.bombs_hit,
            'difficulty': self.difficulty
        }


class GameManager:
    """Manages overall game flow and logic"""
    
    def __init__(self, screen_width, screen_height, spawn_rate=0.06):
        """
        Initialize game manager
        
        Args:
            screen_width: Game screen width
            screen_height: Game screen height
            spawn_rate: Rate at which fruits spawn
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.spawn_rate = spawn_rate
        self.spawn_timer = 0
        self.game_state = GameState()
        self.fruits = []
        self.score_popups = []  # For displaying score indicators
    
    def update(self, dt, fruits_list, collision_detector, spawner):
        """
        Update game logic
        
        Args:
            dt: Delta time
            fruits_list: List of current fruits
            collision_detector: CollisionDetector instance
            spawner: FruitSpawner instance
        """
        self.game_state.update(dt)
        
        # Update fruits
        for fruit in fruits_list[:]:
            fruit.update(dt)
            
            # Check if fruit is off screen (missed)
            if fruit.is_off_screen(self.screen_width, self.screen_height):
                if not fruit.is_sliced():
                    self.game_state.on_fruit_missed()
                    if self.game_state.is_game_over():
                        self.game_state.end_game()
                fruits_list.remove(fruit)
        
        # Handle collisions
        check_bomb_hit = False
        for fruit in fruits_list:
            if fruit.is_sliced() and fruit.fruit_type == FruitType.BOMB:
                check_bomb_hit = True
        
        if check_bomb_hit:
            self.game_state.end_game()
        
        # Update score popups
        for popup in self.score_popups[:]:
            popup['life'] -= dt
            popup['y'] -= 2
            if popup['life'] <= 0:
                self.score_popups.remove(popup)
        
        # Spawn fruits
        self.spawn_timer += dt
        if self.spawn_timer > (1.0 / self.spawn_rate):
            new_fruit = spawner.spawn_fruit()
            fruits_list.append(new_fruit)
            self.spawn_timer = 0
    
    def on_fruit_sliced(self, fruit):
        """
        Handle fruit slicing
        
        Args:
            fruit: The fruit that was sliced
        """
        score_gained = self.game_state.on_fruit_sliced(fruit)
        
        # Create score popup
        pos_x, pos_y = fruit.get_position()
        self.score_popups.append({
            'text': f'+{score_gained}',
            'x': pos_x,
            'y': pos_y,
            'life': 1.0,
            'max_life': 1.0
        })
    
    def get_game_state(self):
        """Get game state object"""
        return self.game_state
    
    def get_score_popups(self):
        """Get current score popups"""
        return self.score_popups
