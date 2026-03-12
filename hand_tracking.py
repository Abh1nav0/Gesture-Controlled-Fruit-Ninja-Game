"""
Hand tracking module using MediaPipe
Detects hand position and fingertip coordinates for gesture control
"""

import cv2
import mediapipe as mp
import numpy as np
from collections import deque
from config import MIN_HAND_CONFIDENCE, TRAIL_LENGTH, TRAIL_COLOR, TRAIL_THICKNESS


class HandTracker:
    """Handles hand detection and tracking using MediaPipe"""
    
    def __init__(self):
        """Initialize MediaPipe hand detector"""
        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=MIN_HAND_CONFIDENCE,
            min_tracking_confidence=MIN_HAND_CONFIDENCE
        )
        self.mp_drawing = mp.solutions.drawing_utils
        
        # Trail for drawing slicing path
        self.trail = deque(maxlen=TRAIL_LENGTH)
        self.prev_fingertip = None
        
    def process_frame(self, frame):
        """
        Process a frame to detect hands and track fingertip
        
        Args:
            frame: OpenCV frame from webcam
            
        Returns:
            tuple: (frame with annotations, fingertip coordinates, hand detected)
        """
        # Flip frame for selfie view
        frame = cv2.flip(frame, 1)
        h, w, c = frame.shape
        
        # Convert BGR to RGB for MediaPipe
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.hands.process(rgb_frame)
        
        fingertip = None
        hand_detected = False
        
        if results.multi_hand_landmarks and results.multi_handedness:
            hand_detected = True
            # Get the first hand (we're only tracking one)
            hand_landmarks = results.multi_hand_landmarks[0]
            
            # Get fingertip (index finger tip is landmark 8)
            fingertip_landmark = hand_landmarks.landmark[8]
            fingertip = (
                int(fingertip_landmark.x * w),
                int(fingertip_landmark.y * h)
            )
            
            # Update trail with new position
            if self.prev_fingertip is not None:
                distance = np.sqrt((fingertip[0] - self.prev_fingertip[0]) ** 2 + 
                                 (fingertip[1] - self.prev_fingertip[1]) ** 2)
                # Only add to trail if moving (avoid static points)
                if distance > 2:
                    self.trail.append(fingertip)
            else:
                self.trail.append(fingertip)
            
            self.prev_fingertip = fingertip
            
            # Draw hand skeleton
            self.mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                self.mp_hands.HAND_CONNECTIONS,
                self.mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=1),
                self.mp_drawing.DrawingSpec(color=(255, 0, 0), thickness=2)
            )
            
            # Draw fingertip as a circle
            cv2.circle(frame, fingertip, 8, (0, 255, 0), -1)
            
        else:
            # Reset trail when hand is not detected
            self.trail.clear()
            self.prev_fingertip = None
        
        # Draw trail
        if len(self.trail) > 1:
            for i in range(len(self.trail) - 1):
                cv2.line(frame, self.trail[i], self.trail[i + 1], 
                        TRAIL_COLOR, TRAIL_THICKNESS)
        
        return frame, fingertip, hand_detected
    
    def get_trail(self):
        """Get the current trail points"""
        return list(self.trail)
    
    def clear_trail(self):
        """Clear the trail"""
        self.trail.clear()
        self.prev_fingertip = None
    
    def release(self):
        """Release MediaPipe resources"""
        self.hands.close()
