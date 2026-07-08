# Animations module
# Handle UI animations like pulsing heart

import time
import math

class AnimationManager:
    """Manage UI animations"""
    
    def __init__(self):
        self.animations = {}
        self.start_time = time.time()
    
    def add_animation(self, name, animation):
        """Add animation to manager"""
        self.animations[name] = animation
    
    def update(self):
        """Update all animations"""
        for animation in self.animations.values():
            animation.update()
    
    def get_value(self, name):
        """Get current animation value"""
        if name in self.animations:
            return self.animations[name].get_value()
        return None

class PulseAnimation:
    """Pulsing animation for heart"""
    
    def __init__(self, min_value=0.5, max_value=1.0, speed=1.0, start_time=None):
        """
        Initialize pulse animation
        
        Args:
            min_value: Minimum intensity (0-1)
            max_value: Maximum intensity (0-1)
            speed: Animation speed multiplier
            start_time: Start time (default: now)
        """
        self.min_value = min_value
        self.max_value = max_value
        self.speed = speed
        self.start_time = start_time or time.time()
        self.duration = 2.0 / speed  # 2 seconds per pulse (adjustable by speed)
    
    def update(self):
        """Update animation state"""
        pass
    
    def get_value(self):
        """Get current pulse value (0-1)"""
        elapsed = time.time() - self.start_time
        cycle = elapsed % self.duration
        progress = cycle / self.duration
        
        # Use sine wave for smooth pulse
        pulse = math.sin(progress * math.pi)
        
        # Map to min-max range
        value = self.min_value + (self.max_value - self.min_value) * pulse
        return value

class ProgressAnimation:
    """Smooth progress bar animation"""
    
    def __init__(self, start=0.0, end=100.0, duration=1.0, start_time=None):
        """
        Initialize progress animation
        
        Args:
            start: Start value
            end: End value
            duration: Animation duration in seconds
            start_time: Start time (default: now)
        """
        self.start = start
        self.end = end
        self.duration = duration
        self.start_time = start_time or time.time()
    
    def update(self):
        """Update animation state"""
        pass
    
    def get_value(self):
        """Get current progress value"""
        elapsed = time.time() - self.start_time
        progress = min(elapsed / self.duration, 1.0)
        
        value = self.start + (self.end - self.start) * progress
        return value
    
    def is_complete(self):
        """Check if animation is complete"""
        elapsed = time.time() - self.start_time
        return elapsed >= self.duration

class BreathingAnimation:
    """Breathing animation (smoother pulse)"""
    
    def __init__(self, min_value=0.3, max_value=1.0, speed=0.5):
        """
        Initialize breathing animation
        
        Args:
            min_value: Minimum intensity
            max_value: Maximum intensity
            speed: Breathing speed (slower = more relaxed)
        """
        self.min_value = min_value
        self.max_value = max_value
        self.speed = speed
        self.start_time = time.time()
        self.period = 4.0 / speed  # 4 seconds per breath cycle
    
    def get_value(self):
        """Get current breathing value"""
        elapsed = time.time() - self.start_time
        cycle = elapsed % self.period
        progress = cycle / self.period
        
        # Use cosine for smoother breathing
        breath = (math.cos(progress * 2 * math.pi) + 1) / 2
        
        # Map to min-max range
        value = self.min_value + (self.max_value - self.min_value) * breath
        return value

class TextFadeAnimation:
    """Text fade in/out animation"""
    
    def __init__(self, duration=1.0, fade_in=True, start_time=None):
        """
        Initialize text fade animation
        
        Args:
            duration: Animation duration in seconds
            fade_in: True for fade in, False for fade out
            start_time: Start time (default: now)
        """
        self.duration = duration
        self.fade_in = fade_in
        self.start_time = start_time or time.time()
    
    def get_value(self):
        """Get current alpha value (0-1)"""
        elapsed = time.time() - self.start_time
        progress = min(elapsed / self.duration, 1.0)
        
        if self.fade_in:
            return progress
        else:
            return 1.0 - progress
    
    def is_complete(self):
        """Check if animation is complete"""
        elapsed = time.time() - self.start_time
        return elapsed >= self.duration
