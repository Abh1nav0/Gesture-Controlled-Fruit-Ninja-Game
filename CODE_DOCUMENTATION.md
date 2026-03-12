# Code Structure Documentation

## Overview

This document explains the architecture and design of the Gesture-Controlled Fruit Ninja Game.

## Module Breakdown

### 1. config.py - Configuration & Constants

**Purpose**: Centralized configuration management for all game settings.

**Key Constants**:

- Screen dimensions (1280x720)
- Game colors (RGB tuples)
- Physics constants (gravity, trail length)
- Difficulty level definitions
- Scoring values
- Hand tracking thresholds

**Usage**: Imported by all other modules to ensure consistency.

```python
from config import SCREEN_WIDTH, SCREEN_HEIGHT, GRAVITY
```

### 2. hand_tracking.py - Hand Detection & Tracking

**Purpose**: Real-time hand detection and finger position tracking using MediaPipe.

**Key Classes**:

#### HandTracker

- **`__init__`**: Initializes MediaPipe hand detection model
- **`process_frame(frame)`**: Processes a webcam frame to detect hands
  - Returns: annotated frame, fingertip position, hand detection status
  - Maintains a trail of finger positions
- **`get_trail()`**: Returns the current finger trail points
- **`clear_trail()`**: Resets the trail
- **`release()`**: Cleans up MediaPipe resources

**Implementation Details**:

- Uses MediaPipe Hands model with single hand tracking
- Index finger (landmark 8) is used as the blade
- Trail is stored in a deque with max length to prevent memory issues
- Draws hand skeleton and fingertip circles on the frame

### 3. fruit.py - Fruit Objects & Physics

**Purpose**: Manages fruit objects, physics simulation, and fruit spawning.

**Key Enums**:

#### FruitType

- NORMAL: Regular fruits (10 points)
- SPECIAL: Gold fruits (20 points)
- BOMB: Bomb objects (end game)

**Key Classes**:

#### Fruit

- **`__init__`**: Creates a fruit with position, velocity, and type
- **`update(dt)`**: Updates physics (gravity, velocity, position)
  - Applies gravity simulation
  - Updates trail position
  - Air resistance reduces velocity over time
- **`is_off_screen()`**: Checks if fruit has left the visible area
- **`slice(angle)`**: Marks fruit as sliced and creates particles
- **`get_position()`**: Returns center position
- **`get_radius()`**: Returns fruit radius
- **`get_score_value()`**: Returns points for this fruit
- **`create_particles()`**: Creates burst effect particles
- **`update_particles(dt)`**: Updates particle physics

#### FruitSpawner

- **`spawn_fruit()`**: Creates a new fruit at random position
  - Random x position across screen width
  - Spawns from bottom with upward velocity
  - Randomly determines fruit type based on probabilities
  - 5% bomb chance, 10% special fruit chance

**Physics Implementation**:

```
- Gravity: Pulls fruit downward at GRAVITY rate
- Velocity: Updated with gravity and air resistance
- Position: Updated based on velocity each frame
- Particles: Individual gravity and lifespan
```

### 4. collision_detection.py - Collision Detection

**Purpose**: Detects collisions between finger trail and fruits.

**Key Classes**:

#### CollisionDetector

- **`check_collision(trail_points, fruits)`**: Main collision check
  - Iterates through each fruit
  - Checks each trail segment against fruit circle
  - Returns list of hit fruits
- **`_line_circle_collision(p1, p2, center, radius)`**: Line-segment to circle collision
  - Uses parametric line equation
  - Calculates closest point on line to circle center
  - Returns true if distance < radius
- **`_calculate_angle(p1, p2)`**: Calculates angle of slice
- **`is_bomb_hit(fruits)`**: Checks if any bomb was sliced
- **`get_sliced_fruits_this_frame()`**: Returns fruit IDs hit this frame

**Algorithm**:
The collision detection uses line-segment to circle distance calculation:

1. Given line segment P1->P2 and circle center C with radius R
2. Calculate parameter t (0 to 1) for closest point on line
3. Find closest point on segment: P = P1 + t(P2 - P1)
4. Calculate distance from C to P
5. Collision if distance < R

### 5. game_logic.py - Game State & Logic

**Purpose**: Manages game state, scoring, and game mechanics.

**Key Classes**:

#### GameState

- **`update(dt)`**: Updates elapsed time and combo timer
- **`start_game()`**: Starts the game
- **`on_fruit_sliced(fruit)`**: Handles fruit slice event
  - Implements combo system
  - Calculates score with multipliers
  - Updates statistics
- **`on_fruit_missed()`**: Handles missed fruit
  - Decreases lives
  - Resets combo
- **`is_game_over()`**: Checks if game should end
- **`get_stats()`**: Returns game statistics dictionary

#### GameManager

- **`update(dt, fruits_list, collision_detector, spawner)`**: Main game update
  - Updates fruit physics
  - Removes off-screen fruits
  - Spawns new fruits based on spawn rate
  - Updates score popups
- **`on_fruit_sliced(fruit)`**: Handles fruit slicing
  - Calls GameState.on_fruit_sliced
  - Creates score popup
- **`get_game_state()`**: Returns GameState object

**Scoring System**:

- Base score: 10 points per normal fruit, 20 for special, -50 for bombs
- Combo multiplier: Each fruit in combo worth (1 + (combo-1) \* 0.2) times base
- Example: Combo of 5 = 1.8x multiplier on each fruit

### 6. main.py - Game Loop & Rendering

**Purpose**: Main game loop, rendering, and user interface.

**Key Classes**:

#### FruitNinjaGame

- **`__init__`**: Initializes Pygame, OpenCV, and all game components
- **`start_new_game(difficulty)`**: Starts a new game session
- **`handle_events()`**: Processes keyboard and quit events
- **`update_webcam()`**: Gets frame from webcam, processes with hand tracker
- **`update_game(dt)`**: Updates game logic
- **`draw_game()`**: Renders game elements
- **`draw_hud()`**: Renders heads-up display with stats
- **`draw_menu()`**: Renders main menu
- **`draw_game_over()`**: Renders game over screen
- **`run()`**: Main game loop
- **`cleanup()`**: Releases resources

**Game States**:

1. **Menu**: User selects difficulty
2. **Playing**: Active gameplay
3. **Game Over**: Shows final stats
4. **Cleanup**: Resources released

**Rendering Pipeline**:

1. Draw webcam frame as background
2. Draw all fruits with outlines
3. Draw particles
4. Draw score popups
5. Draw HUD (score, lives, combo, time)
6. Draw menu or game over screen if needed
7. Update display with pygame.display.flip()

## Data Flow

```
Webcam Frame
    ↓
Hand Tracking (hand_tracking.py)
    ↓ (fingertip position + trail)
Collision Detection (collision_detection.py)
    ↓ (hit fruits list)
Game Logic (game_logic.py)
    ↓ (updated score, combo)
Game Manager (game_logic.py)
    ↓ (game state)
Main Loop (main.py)
    ↓ (render to screen)
Display
```

## Key Design Patterns

### 1. Separation of Concerns

- Hand tracking isolated in hand_tracking.py
- Physics in fruit.py
- Collision logic in collision_detection.py
- Game rules in game_logic.py
- Rendering in main.py

### 2. State Management

- GameState class maintains all game state
- Single source of truth for score, lives, etc.
- GameManager coordinates between components

### 3. Object-Oriented Design

- Each game entity (Fruit, Fruit type) is a class
- Clear interfaces and methods
- Easy to extend with new fruit types or mechanics

### 4. Configuration Externalization

- All magic numbers in config.py
- Easy to tune difficulty and game feel
- Constants shared across modules

## Performance Considerations

1. **Hand Tracking**: Runs on every frame, MediaPipe optimized
2. **Collision Detection**: O(n\*m) where n=trail segments, m=fruits
   - Trail limited to 30 points
   - Fruits limited to 15 on screen
   - Early exit on hit
3. **Rendering**: Optimized Pygame calls
   - Draw order optimized for performance
   - No unnecessary redraws
4. **Memory**: Trail deque limits memory growth

## Extension Points

To add new features:

1. **New Fruit Type**: Add to FruitType enum, update Fruit.\_get_color()
2. **New Game Mechanic**: Add to GameState or GameManager
3. **New Visual Effect**: Add to Fruit.create_particles() or draw methods
4. **Difficulty Level**: Add to DIFFICULTY_LEVELS in config.py
5. **New Gesture**: Modify hand_tracking.py to detect additional gestures

---

**This modular structure makes the game easy to understand, maintain, and extend!**
