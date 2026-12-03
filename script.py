import pyautogui
import keyboard
holding = False

def mouse_toggle():
    global holding
    if not holding:
        pyautogui.mouseDown()
        holding = True
    if holding:
        return

keyboard.add_hotkey('ctrl+h', mouse_toggle)

keyboard.wait()
