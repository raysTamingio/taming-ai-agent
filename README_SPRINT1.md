# Sprint 1: Screen Vision System

## What This Sprint Does

Sprint 1 creates the **vision system** - the AI's eyes. It allows the AI to:
- See your Taming.io game window
- Detect your player (blue circle)
- Detect enemies (red circles)
- Detect food (green dots)
- Extract game state in real-time

## Files

- `sprint_1_screen_vision.py` - Main vision system
- `config.py` - Configuration and settings

## How to Run Sprint 1

### Step 1: Install any missing packages

You already have everything, but just to be safe:

```bash
pip install opencv-python numpy mss pyautogui
```

### Step 2: Start your Taming.io game

Open Taming.io on your PC and get into a game.

### Step 3: Run the vision system test

```bash
python sprint_1_screen_vision.py
```

You'll see:

```
============================================================
SPRINT 1: SCREEN VISION SYSTEM TEST
============================================================

[Vision] Initialized for window: Taming.io
[Vision] Starting live demo for 30 seconds...
[Vision] Press 'q' to quit early
[Vision] This window shows: PLAYER (blue) | ENEMIES (red) | FOOD (green)
```

### Step 4: Watch the visualization

You'll see a window showing:
- **Blue circle** = Your player (if detected)
- **Red circles** = Enemies (if detected)
- **Green dots** = Food (if detected)
- **Text info** = Frame count, positions, counts

### Step 5: Check console output

Every second, you'll see:

```
[Vision] FPS: 29.5 | Player: (960, 540) | Enemies: 3 | Food: 12
```

## Expected Results

✓ **Success**: You see blue/red/green shapes overlaid on your game
✓ **Success**: Console shows player position, enemy count, food count
✓ **Success**: FPS is 25+ (smooth)

## Troubleshooting

### "Could not find game window"
- Make sure Taming.io is open and visible
- Game window should be on your primary monitor
- Try resizing the window to ensure it's visible

### "No blue circle appears"
- Your player might be a different color than blue
- We'll calibrate color detection in a later sprint
- Try moving your player around on screen

### "Red circles appear but player doesn't"
- Same issue - player color needs calibration
- This is expected for now; we'll fix it

### "Very low FPS (< 15)"
- Your PC might be busy
- Try closing other applications
- Full-screen Taming.io for better performance

## What Happens Next (Sprint 2)

Once Sprint 1 works:
- We calibrate color detection specifically for your game colors
- We extract more detailed game state (health bar, score, etc.)
- We prepare the recording system

## Key Code Sections

### Capture a frame:
```python
vision = TamingIOVision()
frame = vision.capture_frame()
```

### Extract player position:
```python
player_pos = vision.extract_player_position(frame)
print(f"Player at: {player_pos}")  # (x, y) pixel coordinates
```

### Extract enemies:
```python
enemies = vision.extract_enemies(frame)
print(f"Found {len(enemies)} enemies")  # List of (x, y, size)
```

### Get full game state:
```python
state = vision.extract_game_state(frame)
print(state)  # Dictionary with all detected objects
```

## What We're Learning

This sprint teaches us:
1. How to capture screen images programmatically
2. How to detect objects by color
3. How to track positions in pixel coordinates
4. How to measure FPS and performance

This is the foundation everything else builds on.

---

**Status**: Ready for testing
**Next Sprint**: Input recording and game state parsing
