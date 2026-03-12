# Configuration settings for the Fruit Ninja game

# Screen dimensions
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
GRAY = (100, 100, 100)
LIGHT_GRAY = (200, 200, 200)

# Game settings
INITIAL_LIVES = 3
COMBO_THRESHOLD = 0.5  # seconds between fruit slices for combo
DIFFICULTY_LEVELS = {
    "easy": {"spawn_rate": 0.12, "fruit_speed": 8},
    "medium": {"spawn_rate": 0.18, "fruit_speed": 10},
    "hard": {"spawn_rate": 0.25, "fruit_speed": 12},
}

# Fruit settings
FRUIT_RADIUS = 25
GRAVITY = 0.5
FRUIT_LIFESPAN = 6  # seconds before fruit disappears
MAX_FRUITS_ON_SCREEN = 40

# Scoring
SCORE_PER_FRUIT = 10
SCORE_PER_BOMB = -50
COMBO_MULTIPLIER = 1.2
PERFECT_FRUIT_BONUS = 25

# Hand tracking settings
MIN_HAND_CONFIDENCE = 0.7
TRAIL_LENGTH = 30
TRAIL_COLOR = (100, 200, 255)
TRAIL_THICKNESS = 3

# Special fruits
SPECIAL_FRUIT_SPAWN_CHANCE = 0.1  # 10% chance for special fruit
SPECIAL_FRUIT_MULTIPLIER = 2  # 2x score
BOMB_SPAWN_CHANCE = 0.05  # 5% chance for bomb
