#!/usr/bin/env python3
"""
Configuration file for Taming.io AI Agent
Store all settings, constants, and calibration values here
"""

# Game window settings
WINDOW_TITLE = "Taming.io"
WINDOW_WIDTH = 1920
WINDOW_HEIGHT = 1080

# Vision system settings
VISION_FRAME_RATE = 30  # Target FPS for vision processing
VISION_CONFIDENCE_THRESHOLD = 0.7  # Minimum confidence for detection

# Color detection ranges (HSV)
# These are starting values and may need calibration
COLOR_RANGES = {
    'player': {
        'lower': (100, 100, 100),
        'upper': (130, 255, 255),
        'description': 'Player (blue)'
    },
    'enemy': {
        'lower': (0, 100, 100),
        'upper': (10, 255, 255),
        'description': 'Enemies (red)'
    },
    'food': {
        'lower': (40, 100, 100),
        'upper': (80, 255, 255),
        'description': 'Food/resources (green)'
    },
    'ally': {
        'lower': (80, 50, 100),
        'upper': (100, 200, 255),
        'description': 'Allies (light blue)'
    }
}

# Learning system settings
LEARNING_MEMORY_SIZE = 10000  # Max stored experiences
LEARNING_BATCH_SIZE = 32
LEARNING_RATE = 0.001

# Input recording settings
MAX_RECORDING_DURATION = 300  # Max seconds per recording
KEY_PRESS_DURATION = 0.1  # How long to hold a key press (seconds)

# AI decision making
DECISION_UPDATE_RATE = 10  # Make decisions every N frames
MIN_DISTANCE_TO_TARGET = 50  # Pixels
MAX_DISTANCE_TO_SCAN = 500  # How far to look for targets

# UI Settings
SIDEBAR_WIDTH = 250
TIP_DISPLAY_TIME = 5  # Seconds to show a tip
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR

# File paths
DATA_DIR = "./data"
MODEL_DIR = "./models"
LOG_DIR = "./logs"
RECORDING_DIR = "./recordings"

# Tips and strategies (will be expanded by user)
BUILT_IN_TIPS = [
    "Flee when health < 20%",
    "Attack weakest enemy first",
    "Collect food when safe",
    "Run from larger enemies",
    "Stay away from edges"
]

print("[Config] Settings loaded")
