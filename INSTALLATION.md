# Installation Guide

Complete step-by-step guide to get the Gesture-Controlled Fruit Ninja game up and running.

## System Requirements

- **Operating System**: Windows, macOS, or Linux
- **Python**: Version 3.7 or higher
- **RAM**: Minimum 4GB
- **Webcam**: Any USB webcam (integrated webcams work fine)
- **Disk Space**: ~500MB for dependencies

## Pre-Installation Checklist

- [ ] Python 3.7+ is installed
- [ ] Webcam is connected and working
- [ ] Internet connection available for package downloads
- [ ] No antivirus blocking Python or pip

## Step-by-Step Installation

### Step 1: Install Python

**macOS:**

```bash
# Using Homebrew
brew install python3

# Verify installation
python3 --version
```

**Windows:**

1. Download from https://www.python.org/downloads/
2. Run installer, check "Add Python to PATH"
3. Verify: `python --version`

**Linux (Ubuntu/Debian):**

```bash
sudo apt-get update
sudo apt-get install python3 python3-venv python3-pip
python3 --version
```

### Step 2: Navigate to Project Directory

**macOS/Linux:**

```bash
cd /Users/YOUR_USERNAME/Desktop/CODINGPROJ/Gesture-Controlled\ Fruit\ Ninja\ Game
```

**Windows:**

```bash
cd C:\Users\YOUR_USERNAME\Desktop\CODINGPROJ\Gesture-Controlled Fruit Ninja Game
```

Or open Terminal/Command Prompt in the project folder.

### Step 3: Create Virtual Environment

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` appear at the beginning of your terminal line.

### Step 4: Upgrade pip

```bash
pip install --upgrade pip
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:

- `opencv-python` - Computer vision library
- `mediapipe` - Hand tracking
- `pygame` - Game rendering
- `numpy` - Numerical computing

**Installation time: 2-5 minutes depending on internet speed**

### Step 6: Verify Installation

```bash
python verify_setup.py
```

This script checks:

- ✓ Python version
- ✓ All required packages
- ✓ Webcam accessibility

**Expected output:**

```
Gesture-Controlled Fruit Ninja - Setup Verification
==================================================
Python Version.........................✓ PASS
OpenCV.................................✓ PASS
MediaPipe..............................✓ PASS
Pygame.................................✓ PASS
NumPy..................................✓ PASS
Webcam.................................✓ PASS
==================================================
Result: 6/6 checks passed

✓ All checks passed! You're ready to play!
Run: python main.py
```

### Step 7: Run the Game

```bash
python main.py
```

The game window should open with the main menu.

## Troubleshooting Installation

### Issue: "Python command not found"

**Solution:**

```bash
# macOS/Linux - use python3 instead
python3 --version
python3 -m pip install --upgrade pip

# Windows - ensure Python is in PATH
# Reinstall Python and check "Add Python to PATH"
```

### Issue: "pip: command not found"

**Solution:**

```bash
# macOS/Linux
python3 -m pip install --upgrade pip

# Windows
python -m pip install --upgrade pip
```

### Issue: "Permission denied" during installation

**Solution:**

```bash
# Use --user flag to install for current user
pip install --user -r requirements.txt

# Or create virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: "No module named 'cv2'" after installation

**Solution:**

```bash
# Reinstall OpenCV
pip uninstall opencv-python
pip install opencv-python==4.8.1.78
```

### Issue: "Webcam not opening" error

**Solution:**

1. Check if another application is using the webcam
2. Restart your computer
3. Check USB connection
4. Try a different USB port
5. Grant camera permissions in System Preferences (macOS)

### Issue: "ModuleNotFoundError" when running game

**Solution:**

1. Ensure virtual environment is activated: `source venv/bin/activate`
2. Reinstall all packages: `pip install --upgrade -r requirements.txt`
3. Verify Python version: `python --version` (should be 3.7+)

### Issue: Package installation is very slow

**Solution:**

```bash
# Use a different pip index (PyPI mirror)
pip install -i https://mirrors.aliyun.com/pypi/simple -r requirements.txt

# Or increase timeout
pip install --default-timeout=1000 -r requirements.txt
```

## Platform-Specific Notes

### macOS

- If using Apple Silicon (M1/M2), use `pip install opencv-python-headless` then `pip install pygame`
- Grant camera permissions when prompted
- May need to allow Terminal in Privacy settings

### Windows

- Ensure Windows Defender isn't blocking Python
- If using WSL (Windows Subsystem for Linux), install normal Windows Python instead
- Visual C++ Runtime may be required (usually prompts to install)

### Linux

- Install additional libraries:

```bash
sudo apt-get install libsm6 libxext6 libxrender-dev
sudo apt-get install libglib2.0-0
```

## Package Versions

The following versions are tested and recommended:

- Python: 3.7 to 3.11
- opencv-python: >= 4.8.0
- mediapipe: >= 0.10.0
- pygame: >= 2.1.0
- numpy: >= 1.20.0

## Deactivating Virtual Environment

When you're done playing, deactivate the virtual environment:

```bash
deactivate
```

The `(venv)` prefix should disappear from your terminal.

## Next Steps

After successful installation:

1. **Read QUICKSTART.md** for gameplay instructions
2. **Read CODE_DOCUMENTATION.md** to understand the code structure
3. **Run the game**: `python main.py`
4. **Start with Easy mode** to get comfortable with hand tracking

## Getting Help

If you encounter issues:

1. Check the troubleshooting section above
2. Verify all steps were completed
3. Run `python verify_setup.py` to identify specific issues
4. Check that your webcam works with other applications first

## Uninstalling

To remove the game and dependencies:

**macOS/Linux:**

```bash
# Remove virtual environment
rm -rf venv

# Remove project folder (optional)
rm -rf "/path/to/Gesture-Controlled Fruit Ninja Game"
```

**Windows:**

```powershell
# Remove virtual environment
rmdir /s venv

# Remove project folder (optional)
rmdir /s "Gesture-Controlled Fruit Ninja Game"
```

---

**Installation complete! Enjoy the game!** 🎮
