# Gesture-Controlled Fruit Ninja Game

A fully playable Fruit Ninja style game that uses real-time hand gesture recognition to slice fruits. No mouse or keyboard required - just use your hands!

## Features

✅ **Real-time Hand Tracking** - Uses MediaPipe to detect and track your hand with high accuracy
✅ **Gesture-Based Interaction** - Slice fruits using your fingertip movement
✅ **Physics-Based Gameplay** - Fruits have realistic gravity and motion physics
✅ **Multiple Difficulty Levels** - Easy, Medium, and Hard modes with different spawn rates
✅ **Scoring System** - Points for slicing fruits, combo multipliers for rapid slices
✅ **Special Items** - Collect special gold fruits for bonus points, avoid bombs!
✅ **Particle Effects** - Visual feedback when fruits are sliced
✅ **Score Display & HUD** - Real-time score, lives, combo, and difficulty display
✅ **Smooth Performance** - Optimized for 60 FPS with concurrent webcam and game processing

## Project Structure

```
Gesture-Controlled Fruit Ninja Game/
├── config.py                 # Configuration and constants
├── hand_tracking.py         # MediaPipe hand detection and tracking
├── fruit.py                 # Fruit objects, physics, and spawning
├── collision_detection.py   # Line-circle collision detection
├── game_logic.py           # Game state and scoring system
├── main.py                 # Main game loop and rendering
└── requirements.txt        # Python dependencies
```

## Requirements

- Python 3.7 or higher
- Webcam
- 4GB RAM minimum

## Installation

### 1. Clone/Download the Repository

Navigate to the project directory:

```bash
cd "Gesture-Controlled Fruit Ninja Game"
```

### 2. Create a Virtual Environment (Recommended)

```bash
# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install packages manually:

```bash
pip install opencv-python mediapipe pygame numpy
```

## Running the Game

```bash
python main.py
```

## How to Play

### Game Controls

- **Press 1**: Start Easy difficulty
- **Press 2**: Start Medium difficulty
- **Press 3**: Start Hard difficulty
- **ESC**: Return to menu or quit
- **SPACE**: Return to menu from game over screen

### Gameplay

1. **Start the Game**: Select a difficulty level from the main menu
2. **Slice Fruits**: Point your hand at the webcam and move your finger quickly to slice fruits
3. **Avoid Bombs**: Black bomb objects will end your game if sliced
4. **Build Combos**: Slice fruits rapidly to build up combo multipliers for extra points
5. **Special Fruits**: Gold fruits give bonus points (2x score)
6. **Don't Miss**: Missing fruits costs you a life. Lose all lives to game over

### Scoring System

- **Normal Fruit**: 10 points
- **Special Fruit (Gold)**: 20 points
- **Combo Multiplier**: Each fruit in a combo is worth 1.2x more points
- **Bomb**: -50 points (and game over!)

## Game Mechanics

### Hand Tracking

- The game uses your **index fingertip** as the virtual blade
- A trail follows your finger showing the slicing path
- Hand detection indicator shows in bottom-right corner

### Fruit Physics

- Fruits spawn from the bottom and move upward
- Gravity pulls fruits back down after reaching peak height
- Each fruit exists for 6 seconds before disappearing
- Missing a fruit costs a life

### Difficulty Levels

| Difficulty | Spawn Rate | Fruit Speed |
| ---------- | ---------- | ----------- |
| Easy       | Slow       | Slow        |
| Medium     | Normal     | Normal      |
| Hard       | Fast       | Fast        |

## Technical Details

### Hand Tracking (`hand_tracking.py`)

- Uses MediaPipe Hands solution for real-time hand detection
- Tracks 21 hand landmarks for accurate positioning
- Maintains a trail of finger positions for collision detection
- Supports single-hand detection

### Fruit Physics (`fruit.py`)

- Realistic gravity simulation
- Air resistance affects velocity
- Three fruit types: Normal, Special (bonus), Bomb
- Particle effects when fruit is sliced

### Collision Detection (`collision_detection.py`)

- Line-circle collision detection between finger trail and fruits
- Calculates slice angle for visual feedback
- Efficient detection with trail optimization

### Game Logic (`game_logic.py`)

- Manages game state and scoring
- Implements combo system with time-based reset
- Handles lives and game over conditions
- Manages difficulty levels and spawn rates

### Rendering (`main.py`)

- Pygame-based rendering at 60 FPS
- Real-time webcam feed as game background
- HUD displays score, lives, combo, time, and difficulty
- Separate screens for menu and game over

## Troubleshooting

### Webcam Not Working

- Check that your webcam is connected and working
- Verify you haven't granted webcam access to other applications
- Try restarting the game

### Hand Not Detected

- Ensure adequate lighting (well-lit room)
- Place your hand in the center of the frame
- Move hand slowly for initial detection
- Avoid fast movements initially

### Low FPS/Lag

- Close other applications using significant CPU
- Reduce screen resolution if needed
- Check CPU usage in system monitor

### Import Errors

- Verify all packages are installed: `pip list`
- Reinstall packages if needed: `pip install --upgrade -r requirements.txt`

## Performance Optimization

The game is optimized for smooth performance:

- Hand tracking runs on each frame with MediaPipe's optimized inference
- Collision detection uses efficient line-circle distance calculation
- Fruit updates are batched for efficient memory usage
- Trail length is limited to prevent memory issues

## Future Enhancements

Potential features for future versions:

- Multi-hand support for 2-player mode
- Leaderboard system
- Sound effects and background music
- More fruit varieties with unique properties
- Power-ups and special events
- Gesture-based menu navigation
- Replay recording and playback

## License

This project is open source and available for educational purposes.

## Author

Created as a demonstration of Python computer vision and game development capabilities.

## Support

For issues or questions:

1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure your webcam is working properly
4. Check that you're running Python 3.7+

---

**Enjoy the game!** 🎮✨
