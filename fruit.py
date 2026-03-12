"""
Fruit module for the Fruit Ninja game
Handles fruit creation, physics, and state management
"""

import math
import random
from enum import Enum
from config import (
    FRUIT_RADIUS, GRAVITY, SCREEN_HEIGHT, FRUIT_LIFESPAN,
    SPECIAL_FRUIT_SPAWN_CHANCE, BOMB_SPAWN_CHANCE, SPECIAL_FRUIT_MULTIPLIER
)


class FruitType(Enum):
    """Fruit types in the game"""
    NORMAL = 1
    SPECIAL = 2
    BOMB = 3


class Fruit:
    """Represents a fruit object in the game"""
    
    def __init__(self, x, y, vx, vy, fruit_type=FruitType.NORMAL):
        """
        Initialize a fruit
        
        Args:
            x: Starting x position
            y: Starting y position
            vx: Velocity in x direction
            vy: Velocity in y direction
            fruit_type: Type of fruit (NORMAL, SPECIAL, BOMB)
        """
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.radius = FRUIT_RADIUS
        self.fruit_type = fruit_type
        self.age = 0  # Time since creation
        self.sliced = False
        self.slice_angle = 0
        self.particles = []  # Particle effects
        
        # Color based on type
        self.color = self._get_color()
        
    def _get_color(self):
        """Get color based on fruit type"""
        if self.fruit_type == FruitType.BOMB:
            return (40, 40, 40)  # Dark gray for bomb
        elif self.fruit_type == FruitType.SPECIAL:
            return (255, 215, 0)  # Gold for special fruit
        else:
            # Random color for normal fruits
            colors = [
                (255, 0, 0),      # Red
                (255, 128, 0),    # Orange
                (255, 255, 0),    # Yellow
                (0, 128, 0),      # Green
                (255, 192, 203),  # Pink
            ]
            return random.choice(colors)
    
    def update(self, dt):
        """
        Update fruit physics
        
        Args:
            dt: Delta time since last update
        """
        if not self.sliced:
            # Apply gravity
            self.vy += GRAVITY
            
            # Update position
            self.x += self.vx
            self.y += self.vy
            
            # Air resistance
            self.vx *= 0.99
        
        self.age += dt
        self.update_particles(dt)
    
    def is_off_screen(self, screen_width, screen_height):
        """Check if fruit is off screen"""
        return (self.y > screen_height + self.radius or 
                self.x < -self.radius or 
                self.x > screen_width + self.radius or
                self.age > FRUIT_LIFESPAN)
    
    def get_position(self):
        """Get fruit center position"""
        return (int(self.x), int(self.y))
    
    def get_radius(self):
        """Get fruit radius"""
        return self.radius
    
    def slice(self, angle):
        """
        Slice the fruit
        
        Args:
            angle: Angle of the slice
        """
        self.sliced = True
        self.slice_angle = angle
        self.create_particles()
    
    def create_particles(self):
        """Create particle effects when fruit is sliced"""
        num_particles = 8
        for i in range(num_particles):
            angle = (360 / num_particles) * i
            speed = random.uniform(3, 8)
            self.particles.append({
                'x': self.x,
                'y': self.y,
                'vx': speed * math.cos(math.radians(angle)),
                'vy': speed * math.sin(math.radians(angle)),
                'life': 1.0,
                'max_life': 1.0
            })
    
    def update_particles(self, dt):
        """Update particle effects"""
        for particle in self.particles[:]:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['vy'] += GRAVITY
            particle['life'] -= dt
            
            if particle['life'] <= 0:
                self.particles.remove(particle)
    
    def get_particles(self):
        """Get particles for rendering"""
        return self.particles
    
    def is_sliced(self):
        """Check if fruit is sliced"""
        return self.sliced
    
    def get_score_value(self):
        """Get score value for this fruit"""
        if self.fruit_type == FruitType.BOMB:
            return -50
        elif self.fruit_type == FruitType.SPECIAL:
            return 10 * SPECIAL_FRUIT_MULTIPLIER
        else:
            return 10


class FruitSpawner:
    """Handles spawning fruits on screen"""
    
    def __init__(self, screen_width, screen_height):
        """
        Initialize fruit spawner
        
        Args:
            screen_width: Game screen width
            screen_height: Game screen height
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
    
    def spawn_fruit(self):
        """
        Spawn a new fruit
        
        Returns:
            Fruit: A new fruit object
        """
        # Random x position
        x = random.randint(FRUIT_RADIUS, self.screen_width - FRUIT_RADIUS)
        
        # Spawn from bottom
        y = self.screen_height
        
        # Random velocity
        vx = random.uniform(-3, 3)
        vy = -random.uniform(18, 28)  # Upward velocity - increased for higher rise
        
        # Determine fruit type
        rand = random.random()
        if rand < BOMB_SPAWN_CHANCE:
            fruit_type = FruitType.BOMB
        elif rand < BOMB_SPAWN_CHANCE + SPECIAL_FRUIT_SPAWN_CHANCE:
            fruit_type = FruitType.SPECIAL
        else:
            fruit_type = FruitType.NORMAL
        
        return Fruit(x, y, vx, vy, fruit_type)
