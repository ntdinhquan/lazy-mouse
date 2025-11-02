import pyautogui
import keyboard
import time
import json
import os
from pynput import mouse

CONFIG_FILE = "hotkey_config.json"

def save_config(hotkey, pos):
    with open(CONFIG_FILE, "w") as f:
        json.dump({"hotkey": hotkey, "pos": pos}, f)
    print(f"Saved hotkey '{hotkey}' with coordinates {pos}")

def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    return None


def select_position_by_click():
    print("\nMove your mouse to the desired position and click to select coordinates.")
    pos = None

    def on_click(x, y, button, pressed):
        nonlocal pos
        if pressed and str(button) == 'Button.left':
            pos = (x, y)
            print(f"[📍] Location selected: {pos}")
            return False  # stop listener

    with mouse.Listener(on_click=on_click) as listener:
        listener.join()

    return pos

# bug not working if user combined hot-keys e.g: ctrl + alt + q, only single key works
def register_hotkey():
    print("\n Enter hot-key you want use (e.g: q, u, a, n):")
    hotkey = input("Hotkey: ").lower().strip()
    return hotkey

def main():
    print("=== lazy mouse program ===")

    config = load_config()
    if config:
        print(f" Previous: Hotkey = {config['hotkey']}, coordinates = {tuple(config['pos'])}")
        choice = input("Do you want choose again with new position and new hot key? (y/n): ").lower()
        if choice == 'n':
            hotkey = config["hotkey"]
            pos = tuple(config["pos"])
        else:
            pos = select_position_by_click()
            hotkey = register_hotkey()
            save_config(hotkey, pos)
    else:
        pos = select_position_by_click()
        hotkey = register_hotkey()
        save_config(hotkey, pos)

    print(f"\n🚀 When you press '{hotkey}', program will be move your mouse to {pos} and click at there.")
    print(" [🤷‍♂️] If you bored with my program u can press ESC to out.\n")

    keyboard.add_hotkey(hotkey, lambda: pyautogui.click(pos[0], pos[1]))
    keyboard.wait('esc')

    print("[🫡] See u later my son.")

if __name__ == "__main__":
    main()
