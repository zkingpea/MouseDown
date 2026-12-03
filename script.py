import pyautogui
import keyboard
holding = False

def mouse_toggle():
    global holding
    if not holding:
        pyautogui.mouseDown()
        holding = True
    else:
        pyautogui.mouseUp()
        holding = False

keyboard.add_hotkey('ctrl+h', mouse_toggle)

keyboard.wait()
