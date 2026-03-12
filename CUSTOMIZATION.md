# Customization Guide

This guide explains how to customize the game to your preferences.

## Easy Customizations (config.py)

All game settings can be modified in `config.py`:

### Screen Dimensions

```python
SCREEN_WIDTH = 1280   # Change to 1920 for wider screen
SCREEN_HEIGHT = 720   # Change to 1080 for taller screen
```

### Game Colors

Add or modify colors:

```python
CUSTOM_COLOR = (R, G, B)  # RGB values 0-255
```

Examples:

```python
LIME_GREEN = (0, 255, 0)
SKY_BLUE = (135, 206, 235)
HOT_PINK = (255, 105, 180)
```

### Game Difficulty

Adjust spawn rates and fruit speeds:

```python
DIFFICULTY_LEVELS = {
    "easy": {"spawn_rate": 0.04, "fruit_speed": 8},
    "medium": {"spawn_rate": 0.06, "fruit_speed": 10},
    "hard": {"spawn_rate": 0.08, "fruit_speed": 12},
    "extreme": {"spawn_rate": 0.12, "fruit_speed": 15},  # New level
}
```

### Fruit Physics

Adjust how fruits behave:

```python
FRUIT_RADIUS = 25      # Larger = easier to hit
GRAVITY = 0.5          # Higher = faster fall
FRUIT_LIFESPAN = 6     # Seconds before disappearing
```

### Scoring System

Modify how many points you get:

```python
SCORE_PER_FRUIT = 10              # Points for normal fruit
COMBO_MULTIPLIER = 1.2            # Combo bonus per slice
SPECIAL_FRUIT_MULTIPLIER = 2      # Special fruit multiplier
```

### Spawn Probabilities

Change how often special items appear:

```python
SPECIAL_FRUIT_SPAWN_CHANCE = 0.1  # 10% = 1 in 10 fruits
BOMB_SPAWN_CHANCE = 0.05          # 5% = 1 in 20 fruits
```

Higher values = more frequent spawns

### Hand Tracking Settings

Adjust hand detection sensitivity:

```python
MIN_HAND_CONFIDENCE = 0.7    # 0-1, higher = stricter detection
TRAIL_LENGTH = 30            # More = smoother trail
TRAIL_THICKNESS = 3          # Pixel thickness
```

## Intermediate Customizations

### Adding Custom Fruit Colors

Edit `fruit.py` in the `Fruit._get_color()` method:

```python
def _get_color(self):
    """Get color based on fruit type"""
    if self.fruit_type == FruitType.BOMB:
        return (40, 40, 40)
    elif self.fruit_type == FruitType.SPECIAL:
        return (255, 215, 0)
    else:
        colors = [
            (255, 0, 0),      # Red - Apple
            (255, 128, 0),    # Orange - Orange
            (255, 255, 0),    # Yellow - Banana
            (0, 128, 0),      # Green - Lime
            (255, 192, 203),  # Pink - Watermelon
            (128, 0, 128),    # Purple - Grape (new)
        ]
        return random.choice(colors)
```

### Changing Particle Effects

Edit `fruit.py` in the `Fruit.create_particles()` method:

```python
def create_particles(self):
    """Create particle effects when fruit is sliced"""
    num_particles = 12  # More particles = more visual effect
    for i in range(num_particles):
        angle = (360 / num_particles) * i
        speed = random.uniform(5, 10)  # Faster particles
        self.particles.append({
            'x': self.x,
            'y': self.y,
            'vx': speed * math.cos(math.radians(angle)),
            'vy': speed * math.sin(math.radians(angle)),
            'life': 1.5,  # Particles last longer
            'max_life': 1.5
        })
```

### Adjusting Game Lives

Edit `config.py`:

```python
INITIAL_LIVES = 5  # Start with 5 lives instead of 3
```

### Changing Combo Threshold

Edit `config.py`:

```python
COMBO_THRESHOLD = 0.3  # Stricter combo (must slice faster)
COMBO_THRESHOLD = 1.0  # Easier combo (more forgiving)
```

## Advanced Customizations

### Adding New Fruit Type

1. Edit `fruit.py` - Add to FruitType enum:

```python
class FruitType(Enum):
    NORMAL = 1
    SPECIAL = 2
    BOMB = 3
    FROZEN = 4  # New type
```

2. Update `Fruit._get_color()`:

```python
elif self.fruit_type == FruitType.FROZEN:
    return (100, 200, 255)  # Light blue
```

3. Update `FruitSpawner.spawn_fruit()` in `fruit.py`:

```python
FROZEN_SPAWN_CHANCE = 0.03
rand = random.random()
if rand < BOMB_SPAWN_CHANCE:
    fruit_type = FruitType.BOMB
elif rand < BOMB_SPAWN_CHANCE + FROZEN_SPAWN_CHANCE:
    fruit_type = FruitType.FROZEN
elif rand < BOMB_SPAWN_CHANCE + FROZEN_SPAWN_CHANCE + SPECIAL_FRUIT_SPAWN_CHANCE:
    fruit_type = FruitType.SPECIAL
else:
    fruit_type = FruitType.NORMAL
```

4. Update `Fruit.get_score_value()` in `fruit.py`:

```python
def get_score_value(self):
    """Get score value for this fruit"""
    if self.fruit_type == FruitType.BOMB:
        return -50
    elif self.fruit_type == FruitType.FROZEN:
        return 15  # Between normal and special
    elif self.fruit_type == FruitType.SPECIAL:
        return 10 * SPECIAL_FRUIT_MULTIPLIER
    else:
        return 10
```

### Changing Hand Detection Sensitivity

Edit `hand_tracking.py`:

```python
self.hands = self.mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.5,  # Lower = more sensitive
    min_tracking_confidence=0.5
)
```

### Adjusting Trail Color and Appearance

Edit `config.py`:

```python
TRAIL_COLOR = (100, 200, 255)  # Light blue
TRAIL_THICKNESS = 5            # Thicker trail
```

### Custom Game Menu

Edit `main.py` in the `draw_menu()` method to change menu text, colors, and layout.

### Modifying Font Sizes

Edit `main.py` in `__init__`:

```python
self.font_large = pygame.font.Font(None, 96)   # Bigger title
self.font_medium = pygame.font.Font(None, 60)  # Bigger stats
```

## Performance Tuning

### Improve Performance on Slow Computers

In `config.py`:

```python
SCREEN_WIDTH = 960    # Lower resolution
SCREEN_HEIGHT = 540

MAX_FRUITS_ON_SCREEN = 10  # Fewer fruits at once

FPS = 30  # Lower frame rate
```

### Increase Challenge

In `config.py`:

```python
INITIAL_LIVES = 1      # Hardcore mode

SPECIAL_FRUIT_SPAWN_CHANCE = 0.01   # Rare bonuses
BOMB_SPAWN_CHANCE = 0.15             # More frequent bombs

COMBO_THRESHOLD = 0.2  # Must slice very quickly
```

### Easier Mode

In `config.py`:

```python
INITIAL_LIVES = 10     # Many lives

FRUIT_RADIUS = 40      # Bigger, easier targets
GRAVITY = 0.3          # Slower fall
FRUIT_LIFESPAN = 10    # Longer to slice

SCORE_PER_FRUIT = 25   # More points
```

## Recommended Customization Profiles

### "Chill Mode" - Relaxing gameplay

```python
INITIAL_LIVES = 10
GRAVITY = 0.2
FRUIT_RADIUS = 40
COMBO_THRESHOLD = 1.5  # Easy combos
DIFFICULTY_LEVELS["easy"]["spawn_rate"] = 0.02
```

### "Speedrun" - Fast, intense gameplay

```python
INITIAL_LIVES = 1
GRAVITY = 1.0          # Fast falling
FRUIT_RADIUS = 15      # Tiny fruits
COMBO_THRESHOLD = 0.1  # Demanding
DIFFICULTY_LEVELS["hard"]["spawn_rate"] = 0.15
```

### "Practice" - For learning gestures

```python
INITIAL_LIVES = 999
DIFFICULTY_LEVELS["easy"]["spawn_rate"] = 0.02
MIN_HAND_CONFIDENCE = 0.5  # More forgiving
FRUIT_LIFESPAN = 10        # More time
```

## Configuration Backup

Before making major changes, backup your config:

```bash
cp config.py config.py.backup
```

To restore:

```bash
cp config.py.backup config.py
```

## Tips for Customization

1. **Start small** - Change one setting at a time
2. **Test frequently** - Run the game after each change
3. **Document changes** - Add comments to explain custom values
4. **Keep backups** - Save original config.py
5. **Balance gameplay** - Don't make it too easy or too hard
6. **Consider difficulty progression** - Match custom settings to intended difficulty level

## Common Customization Questions

**Q: How do I make the game easier?**
A: Increase `INITIAL_LIVES`, increase `FRUIT_RADIUS`, decrease `BOMB_SPAWN_CHANCE`, decrease `spawn_rate`

**Q: How do I make it harder?**
A: Decrease `INITIAL_LIVES`, decrease `FRUIT_RADIUS`, increase `BOMB_SPAWN_CHANCE`, increase `spawn_rate`

**Q: How do I make combos easier to maintain?**
A: Increase `COMBO_THRESHOLD` (more forgiving time window)

**Q: How do I improve performance?**
A: Decrease `SCREEN_WIDTH/HEIGHT`, decrease `spawn_rate`, decrease `FPS`, lower `MIN_HAND_CONFIDENCE`

**Q: Can I add more difficulty levels?**
A: Yes! Add to `DIFFICULTY_LEVELS` dict in config.py with custom spawn_rate and fruit_speed

---

**Have fun customizing!** Experiment and find the settings that work best for you! 🎮
