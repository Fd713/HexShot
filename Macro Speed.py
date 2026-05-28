import time
import threading
import keyboard
import win32api
import win32con
from pynput.keyboard import Controller, Key

keyboard_controller = Controller()

running = True
macro_enabled = True
combo_active = False

def press_right_mouse():
    win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTDOWN, 0, 0)

def release_right_mouse():
    win32api.mouse_event(win32con.MOUSEEVENTF_RIGHTUP, 0, 0)

def hold_combo():
    press_right_mouse()
    keyboard_controller.press(Key.space)
    keyboard_controller.press('d')

def release_combo():
    release_right_mouse()
    keyboard_controller.release(Key.space)
    keyboard_controller.release('d')

def shift_pulse_loop():
    while running:
        if macro_enabled and combo_active:
            keyboard_controller.press(Key.shift)
            time.sleep(0.002)
            keyboard_controller.release(Key.shift)
            time.sleep(0.002)
        else:
            time.sleep(0.002)

def watch_trigger():
    global combo_active
    was_active = False

    while running:
        active_now = macro_enabled and keyboard.is_pressed("d") and keyboard.is_pressed("space")

        if active_now and not was_active:
            hold_combo()
            combo_active = True

        elif not active_now and was_active:
            combo_active = False
            release_combo()

        was_active = active_now
        time.sleep(0.002)

def toggle_macro():
    global macro_enabled, combo_active
    macro_enabled = not macro_enabled
    print("Macro:", "Enabled" if macro_enabled else "Disabled")

    if not macro_enabled and combo_active:
        combo_active = False
        release_combo()

def main():
    global running

    print("Start Macro Speed ...")

    t1 = threading.Thread(target=watch_trigger, daemon=True)
    t2 = threading.Thread(target=shift_pulse_loop, daemon=True)

    t1.start()
    t2.start()

    keyboard.on_press_key('delete', lambda _: toggle_macro())

    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        running = False
        combo_active = False
        release_combo()
        print("\nProgram terminated.")

if __name__ == "__main__":
    main()
