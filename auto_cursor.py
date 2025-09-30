import pyautogui
import random
import time

# Safety settings
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 1  # Wait 1 second after each PyAutoGUI call

def move_cursor_randomly_slow():
    screen_width, screen_height = pyautogui.size()

    try:
        print("Slow cursor movement started. Move mouse to screen corner to stop.")

        while True:
            # Choose a small movement range to look natural (simulate human laziness)
            delta_x = random.randint(-100, 100)
            delta_y = random.randint(-100, 100)

            # Get current position
            current_x, current_y = pyautogui.position()

            # Calculate new position (stay inside screen boundaries)
            new_x = max(0, min(screen_width - 1, current_x + delta_x))
            new_y = max(0, min(screen_height - 1, current_y + delta_y))

            # Move slowly and randomly like a human
            move_duration = random.uniform(8.0, 15.0)  # Takes 8–15 seconds to move
            pyautogui.moveTo(new_x, new_y, duration=move_duration)

            # Pause for a random idle time (simulate thinking)
            idle_time = random.uniform(10.0, 30.0)  # Pause 10–30 seconds
            time.sleep(idle_time)

    except KeyboardInterrupt:
        print("\nProgram manually stopped.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    print("Starting slow cursor mover in 3 seconds...")
    time.sleep(3)
    move_cursor_randomly_slow()
