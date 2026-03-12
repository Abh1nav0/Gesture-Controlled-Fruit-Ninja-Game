# Quick Start Guide

## Installation (Mac/Linux)

```bash
# Navigate to project directory
cd "Gesture-Controlled Fruit Ninja Game"

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py
```

## Installation (Windows)

```bash
# Navigate to project directory
cd "Gesture-Controlled Fruit Ninja Game"

# Create virtual environment
python -m venv venv
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the game
python main.py
```

## First Time Setup Checklist

- [ ] Python 3.7+ installed and working
- [ ] Webcam connected and functional
- [ ] Virtual environment created and activated
- [ ] All packages installed from requirements.txt
- [ ] Adequate lighting in your play area
- [ ] Enough space to move your hand freely

## Basic Gameplay Flow

1. **Launch Game**: Run `python main.py`
2. **Select Difficulty**: Press 1, 2, or 3
3. **Play**: Slice fruits with your hand movements
4. **Game Over**: View your score and stats
5. **Return to Menu**: Press Space or ESC

## Hand Positioning Tips

- **Optimal Distance**: 1-2 feet from webcam
- **Lighting**: Ensure good lighting on your hand
- **Frame**: Keep your hand visible in the webcam feed
- **Movement**: Swift slicing motions work best
- **Finger Tracking**: Index finger (pointing finger) is used as the blade

## Keyboard Shortcuts

| Key   | Action                        |
| ----- | ----------------------------- |
| 1     | Start Easy Mode               |
| 2     | Start Medium Mode             |
| 3     | Start Hard Mode               |
| ESC   | Return to Menu / Quit         |
| SPACE | Return to Menu from Game Over |

## Performance Tips

- Close unnecessary applications before playing
- Ensure good lighting in your space
- Use a well-lit, neutral background
- Position your webcam at eye level
- Avoid reflective surfaces behind you

## Troubleshooting Quick Fixes

### "No module named 'cv2'"

```bash
pip install opencv-python
```

### "No module named 'mediapipe'"

```bash
pip install mediapipe
```

### "No module named 'pygame'"

```bash
pip install pygame
```

### Webcam not opening

- Check if another application is using the webcam
- Restart your computer
- Try unplugging and replugging the webcam

### Hand not detecting

- Increase lighting in your room
- Move closer to the webcam (1-2 feet)
- Make sure your whole hand is visible
- Try moving hand slowly first to establish tracking

---

**Ready to play? Launch with: `python main.py`**
