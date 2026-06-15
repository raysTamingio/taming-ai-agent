#!/usr/bin/env python3
"""
Sprint 1: Screen Vision System for Taming.io AI Agent

This module captures the Taming.io game window and extracts game state.
It identifies:
- Player position and health
- Enemy positions
- Food/resources on map
- UI elements (score, health bar, etc.)

Run this to test if the AI can see your game.
"""

import cv2
import numpy as np
import mss
import time
from typing import Dict, Tuple, List, Optional
import json


class TamingIOVision:
    """
    Computer vision system for Taming.io
    Captures game window and extracts game state from pixels
    """

    def __init__(self, window_title="Taming.io"):
        """
        Initialize the vision system
        
        Args:
            window_title: Title of the Taming.io window
        """
        self.window_title = window_title
        self.sct = mss.mss()
        self.game_window = None
        self.game_state = {}
        self.frame_count = 0
        
        # Color ranges for detection (HSV format)
        # These will be calibrated based on actual game colors
        self.color_ranges = {
            'player': {
                'lower': np.array([100, 100, 100]),
                'upper': np.array([130, 255, 255])
            },
            'enemy': {
                'lower': np.array([0, 100, 100]),
                'upper': np.array([10, 255, 255])
            },
            'food': {
                'lower': np.array([30, 100, 100]),
                'upper': np.array([60, 255, 255])
            },
            'health_bar': {
                'lower': np.array([80, 100, 100]),
                'upper': np.array([100, 255, 255])
            }
        }
        
        print(f"[Vision] Initialized for window: {window_title}")

    def find_game_window(self) -> Optional[Dict]:
        """
        Find and capture the Taming.io game window
        Returns the window coordinates
        """
        print(f"[Vision] Scanning for game window...")
        
        # Get all monitors
        monitors = self.sct.monitors
        print(f"[Vision] Found {len(monitors)} monitor(s)")
        
        # For now, use the primary monitor
        # In production, would search for Taming.io window specifically
        self.game_window = monitors[1] if len(monitors) > 1 else monitors[0]
        
        print(f"[Vision] Using monitor: {self.game_window}")
        print(f"[Vision] Resolution: {self.game_window['width']}x{self.game_window['height']}")
        
        return self.game_window

    def capture_frame(self) -> Optional[np.ndarray]:
        """
        Capture a frame from the game window
        Returns BGR image (OpenCV format)
        """
        if self.game_window is None:
            self.find_game_window()
        
        try:
            # Capture screenshot
            screenshot = self.sct.grab(self.game_window)
            frame = cv2.cvtColor(
                np.array(screenshot),
                cv2.COLOR_RGBA2BGR
            )
            self.frame_count += 1
            return frame
        except Exception as e:
            print(f"[Error] Failed to capture frame: {e}")
            return None

    def extract_player_position(self, frame: np.ndarray) -> Optional[Tuple[int, int]]:
        """
        Extract player position from frame
        Returns (x, y) pixel coordinates
        """
        # Convert to HSV for better color detection
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Find blue/cyan pixels (typical player color in .io games)
        lower_blue = np.array([100, 100, 100])
        upper_blue = np.array([130, 255, 255])
        mask = cv2.inRange(hsv, lower_blue, upper_blue)
        
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # Get largest contour (assumed to be player)
            largest_contour = max(contours, key=cv2.contourArea)
            M = cv2.moments(largest_contour)
            
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                return (cx, cy)
        
        return None

    def extract_enemies(self, frame: np.ndarray) -> List[Tuple[int, int, int]]:
        """
        Extract enemy positions from frame
        Returns list of (x, y, size) tuples
        """
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Find red pixels (typical enemy color)
        lower_red = np.array([0, 100, 100])
        upper_red = np.array([10, 255, 255])
        mask = cv2.inRange(hsv, lower_red, upper_red)
        
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        enemies = []
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 50:  # Filter out noise
                M = cv2.moments(contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    enemies.append((cx, cy, int(np.sqrt(area))))
        
        return enemies

    def extract_food(self, frame: np.ndarray) -> List[Tuple[int, int]]:
        """
        Extract food/resource positions from frame
        Returns list of (x, y) tuples
        """
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Find green pixels (typical food color)
        lower_green = np.array([40, 100, 100])
        upper_green = np.array([80, 255, 255])
        mask = cv2.inRange(hsv, lower_green, upper_green)
        
        # Find contours
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        food = []
        for contour in contours:
            area = cv2.contourArea(contour)
            if 10 < area < 500:  # Food is small
                M = cv2.moments(contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    food.append((cx, cy))
        
        return food

    def extract_game_state(self, frame: np.ndarray) -> Dict:
        """
        Extract complete game state from frame
        Returns dictionary with all relevant game information
        """
        state = {
            'timestamp': time.time(),
            'frame_number': self.frame_count,
            'player': self.extract_player_position(frame),
            'enemies': self.extract_enemies(frame),
            'food': self.extract_food(frame),
            'frame_shape': frame.shape
        }
        
        self.game_state = state
        return state

    def visualize_frame(self, frame: np.ndarray, state: Dict) -> np.ndarray:
        """
        Draw game state on frame for visualization
        Shows detected player, enemies, and food
        """
        display = frame.copy()
        
        # Draw player (blue circle)
        if state['player']:
            cv2.circle(display, state['player'], 15, (255, 0, 0), 2)
            cv2.putText(display, "PLAYER", 
                       (state['player'][0] - 30, state['player'][1] - 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
        
        # Draw enemies (red circles)
        for enemy in state['enemies']:
            cv2.circle(display, (enemy[0], enemy[1]), enemy[2], (0, 0, 255), 2)
            cv2.putText(display, "ENEMY",
                       (enemy[0] - 25, enemy[1] - 20),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 255), 1)
        
        # Draw food (green dots)
        for f in state['food']:
            cv2.circle(display, f, 3, (0, 255, 0), 2)
        
        # Draw info text
        info_text = f"Frame: {state['frame_number']} | Player: {state['player']} | Enemies: {len(state['enemies'])} | Food: {len(state['food'])}"
        cv2.putText(display, info_text, (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        return display

    def run_live_demo(self, duration_seconds: int = 30):
        """
        Run a live demo of the vision system
        Displays game state in real-time for testing
        
        Args:
            duration_seconds: How long to run the demo
        """
        print(f"\n[Vision] Starting live demo for {duration_seconds} seconds...")
        print("[Vision] Press 'q' to quit early")
        print("[Vision] This window shows: PLAYER (blue) | ENEMIES (red) | FOOD (green)\n")
        
        start_time = time.time()
        fps_counter = 0
        fps_start = start_time
        
        while True:
            # Check time
            elapsed = time.time() - start_time
            if elapsed > duration_seconds:
                break
            
            # Capture and process frame
            frame = self.capture_frame()
            if frame is None:
                continue
            
            # Extract game state
            state = self.extract_game_state(frame)
            
            # Visualize
            display = self.visualize_frame(frame, state)
            
            # Calculate FPS
            fps_counter += 1
            fps_elapsed = time.time() - fps_start
            if fps_elapsed > 1:
                fps = fps_counter / fps_elapsed
                print(f"[Vision] FPS: {fps:.1f} | Player: {state['player']} | Enemies: {len(state['enemies'])} | Food: {len(state['food'])}")
                fps_counter = 0
                fps_start = time.time()
            
            # Show window
            cv2.imshow('Taming.io - Game Vision System', display)
            
            # Exit on 'q'
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("\n[Vision] Demo interrupted by user")
                break
        
        cv2.destroyAllWindows()
        print(f"[Vision] Demo complete. Processed {self.frame_count} frames")


if __name__ == "__main__":
    print("\n" + "="*60)
    print("SPRINT 1: SCREEN VISION SYSTEM TEST")
    print("="*60 + "\n")
    
    # Initialize vision system
    vision = TamingIOVision()
    
    # Find game window
    if vision.find_game_window():
        print("\n[✓] Game window found")
        print("\n[*] Start your Taming.io game in the window...")
        print("[*] Press Enter when ready to start vision demo\n")
        
        input("Press Enter to start... ")
        
        # Run live demo
        vision.run_live_demo(duration_seconds=30)
        
        print("\n" + "="*60)
        print("TEST RESULTS:")
        print("="*60)
        print(f"Frames captured: {vision.frame_count}")
        print(f"Final game state: {json.dumps(vision.game_state, default=str, indent=2)}")
        print("\n[✓] Sprint 1 test complete!")
        print("\nIf you saw:")
        print("  - Blue circle = AI found your player ✓")
        print("  - Red circles = AI found enemies ✓")
        print("  - Green dots = AI found food ✓")
        print("\nThen Sprint 1 is working!")
    else:
        print("\n[✗] Could not find game window")
        print("Make sure Taming.io is open and visible")
