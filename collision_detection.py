"""
Collision detection module
Handles detection of finger trail collisions with fruits
"""

import math
from fruit import FruitType


class CollisionDetector:
    """Handles collision detection between finger trail and fruits"""
    
    def __init__(self):
        """Initialize collision detector"""
        self.last_collision_fruits = set()  # Track which fruits were hit in this frame
    
    def check_collision(self, trail_points, fruits):
        """
        Check for collisions between trail and fruits
        
        Args:
            trail_points: List of (x, y) points forming the finger trail
            fruits: List of Fruit objects
            
        Returns:
            list: List of fruits that were hit
        """
        hit_fruits = []
        self.last_collision_fruits.clear()
        
        if not trail_points or len(trail_points) < 2:
            return hit_fruits
        
        for fruit in fruits:
            if fruit.is_sliced():
                continue
            
            # Check if any segment of the trail intersects with the fruit
            fruit_x, fruit_y = fruit.get_position()
            fruit_radius = fruit.get_radius()
            
            for i in range(len(trail_points) - 1):
                p1 = trail_points[i]
                p2 = trail_points[i + 1]
                
                if self._line_circle_collision(p1, p2, (fruit_x, fruit_y), fruit_radius):
                    if fruit not in hit_fruits:
                        hit_fruits.append(fruit)
                        self.last_collision_fruits.add(id(fruit))
                    # Calculate slice angle
                    angle = self._calculate_angle(p1, p2)
                    fruit.slice(angle)
                    break
        
        return hit_fruits
    
    def _line_circle_collision(self, p1, p2, center, radius):
        """
        Check if a line segment collides with a circle
        
        Args:
            p1: Start point of line segment
            p2: End point of line segment
            center: Center of circle
            radius: Radius of circle
            
        Returns:
            bool: True if collision detected
        """
        # Vector from p1 to p2
        dx = p2[0] - p1[0]
        dy = p2[1] - p1[1]
        
        # Vector from p1 to circle center
        fx = center[0] - p1[0]
        fy = center[1] - p1[1]
        
        # Length squared of the line segment
        line_len_sq = dx * dx + dy * dy
        
        if line_len_sq == 0:
            # p1 and p2 are the same point
            dist = math.sqrt(fx * fx + fy * fy)
            return dist < radius
        
        # Parameter t of the closest point on the line segment
        t = max(0, min(1, (fx * dx + fy * dy) / line_len_sq))
        
        # Closest point on the line segment
        closest_x = p1[0] + t * dx
        closest_y = p1[1] + t * dy
        
        # Distance from center to closest point
        dist_x = center[0] - closest_x
        dist_y = center[1] - closest_y
        dist = math.sqrt(dist_x * dist_x + dist_y * dist_y)
        
        return dist < radius
    
    def _calculate_angle(self, p1, p2):
        """
        Calculate angle of a line segment
        
        Args:
            p1: Start point
            p2: End point
            
        Returns:
            float: Angle in degrees
        """
        dx = p2[0] - p1[0]
        dy = p2[1] - p1[1]
        angle = math.degrees(math.atan2(dy, dx))
        return angle
    
    def is_bomb_hit(self, fruits):
        """
        Check if a bomb was hit
        
        Args:
            fruits: List of Fruit objects
            
        Returns:
            bool: True if a bomb was hit
        """
        for fruit in fruits:
            if fruit.fruit_type == FruitType.BOMB and fruit.is_sliced():
                return True
        return False
    
    def get_sliced_fruits_this_frame(self):
        """Get fruits that were sliced in the current frame"""
        return self.last_collision_fruits
