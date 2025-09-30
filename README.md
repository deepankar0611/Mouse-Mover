# Mouse Mover

A Python application that automatically moves your mouse cursor in slow, natural movements to prevent your computer from going to sleep or appearing idle.

## Features

- **Natural Movement**: Simulates human-like cursor movements with random patterns
- **Slow Movement**: Takes 8-15 seconds to complete each movement for realistic behavior
- **Random Idle Time**: Pauses for 10-30 seconds between movements to simulate thinking
- **Safety Features**: Built-in failsafe - move mouse to screen corner to stop
- **Screen Boundary Protection**: Ensures cursor stays within screen boundaries

## Requirements

- Python 3.6+
- pyautogui library

## Installation

1. Clone this repository:
```bash
git clone https://github.com/deepankar0611/Mouse-Mover.git
cd Mouse-Mover
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the mouse mover:
```bash
python auto_cursor.py
```

The program will:
1. Wait 3 seconds before starting
2. Begin slow, random cursor movements
3. Continue until you move the mouse to a screen corner (failsafe) or press Ctrl+C

## Safety Features

- **Failsafe**: Move your mouse to any screen corner to immediately stop the program
- **Keyboard Interrupt**: Press Ctrl+C to stop the program
- **Built-in Pauses**: 1-second pause after each PyAutoGUI call to prevent overwhelming the system

## How It Works

The application uses PyAutoGUI to:
1. Get current screen dimensions
2. Calculate random movement deltas (-100 to +100 pixels)
3. Move the cursor slowly over 8-15 seconds
4. Wait 10-30 seconds before the next movement
5. Repeat until stopped

## Use Cases

- Prevent computer from going to sleep during long processes
- Maintain "active" status in applications that track user activity
- Keep screen savers from activating
- Simulate user presence during automated tasks

## Disclaimer

This tool is for legitimate use cases such as preventing system sleep during long-running processes. Please use responsibly and in accordance with your organization's policies.

## License

This project is open source and available under the MIT License.
