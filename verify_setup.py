#!/usr/bin/env python3
"""
Installation verification script
Checks that all dependencies are properly installed
"""

import sys
import subprocess

def check_python_version():
    """Check Python version"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor} (Need 3.7+)")
        return False

def check_package(package_name, import_name=None):
    """Check if a package is installed"""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        print(f"✓ {package_name} installed")
        return True
    except ImportError:
        print(f"✗ {package_name} NOT installed")
        return False

def check_opencv():
    """Check OpenCV installation"""
    print("\nChecking computer vision libraries...")
    try:
        import cv2
        print(f"✓ OpenCV {cv2.__version__} installed")
        return True
    except ImportError:
        print("✗ OpenCV NOT installed")
        return False

def check_mediapipe():
    """Check MediaPipe installation"""
    try:
        import mediapipe
        print(f"✓ MediaPipe {mediapipe.__version__} installed")
        return True
    except ImportError:
        print("✗ MediaPipe NOT installed")
        return False

def check_pygame():
    """Check Pygame installation"""
    print("\nChecking game engine...")
    try:
        import pygame
        print(f"✓ Pygame {pygame.__version__} installed")
        return True
    except ImportError:
        print("✗ Pygame NOT installed")
        return False

def check_numpy():
    """Check NumPy installation"""
    print("\nChecking numerical library...")
    try:
        import numpy
        print(f"✓ NumPy {numpy.__version__} installed")
        return True
    except ImportError:
        print("✗ NumPy NOT installed")
        return False

def check_webcam():
    """Check if webcam is accessible"""
    print("\nChecking webcam access...")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✓ Webcam accessible")
            cap.release()
            return True
        else:
            print("✗ Webcam NOT accessible (may be in use by another app)")
            return False
    except Exception as e:
        print(f"✗ Error checking webcam: {e}")
        return False

def main():
    """Run all checks"""
    print("=" * 50)
    print("Gesture-Controlled Fruit Ninja - Setup Verification")
    print("=" * 50)
    
    checks = [
        ("Python Version", check_python_version),
        ("OpenCV", check_opencv),
        ("MediaPipe", check_mediapipe),
        ("Pygame", check_pygame),
        ("NumPy", check_numpy),
        ("Webcam", check_webcam),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append((name, result))
        except Exception as e:
            print(f"Error checking {name}: {e}")
            results.append((name, False))
    
    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{name:.<40} {status}")
    
    print("=" * 50)
    print(f"Result: {passed}/{total} checks passed")
    
    if passed == total:
        print("\n✓ All checks passed! You're ready to play!")
        print("Run: python main.py")
    else:
        print("\n✗ Some checks failed. Please install missing packages:")
        print("pip install -r requirements.txt")
    
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())
