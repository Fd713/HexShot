import time
import subprocess
import sys
import win32api
import win32con
import keyboard
import threading
from pynput.keyboard import Controller

keyboard_controller = Controller()
running = True
macro_enabled = True
right_button_state = False
VK_RBUTTON = 0x02

def check_right_button():
    global right_button_state
    while running:
        current_state = win32api.GetAsyncKeyState(VK_RBUTTON) & 0x8000
        if not current_state and right_button_state:
            if macro_enabled:
                execute_macro()
        right_button_state = bool(current_state)
        time.sleep(0.001)

def execute_macro():
    keyboard_controller.press('q')
    time.sleep(0.022)
    keyboard_controller.release('q')
    time.sleep(0.022)
    keyboard_controller.press('e')
    time.sleep(0.022)
    keyboard_controller.release('e')
    time.sleep(0.022)
    keyboard_controller.press('q')
    time.sleep(0.022)
    keyboard_controller.release('q')
    time.sleep(0.022)
    keyboard_controller.press('=')
    time.sleep(0.022)
    keyboard_controller.release('=')
    time.sleep(0.022)

def toggle_macro():
    global macro_enabled
    macro_enabled = not macro_enabled
    print("Macro:", "Enabled" if macro_enabled else "Disabled")

def main():
    global running

    print("Start Macro E Q ...")

    mouse_thread = threading.Thread(target=check_right_button)
    mouse_thread.daemon = True
    mouse_thread.start()

    keyboard.on_press_key('delete', lambda _: toggle_macro())

    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        running = False
        print("\nProgram terminated.")

if __name__ == "__main__":
    main()
