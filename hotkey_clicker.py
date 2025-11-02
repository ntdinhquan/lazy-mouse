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
    print(f"[✅] Đã lưu hotkey '{hotkey}' với tọa độ {pos}")

def load_config():
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    return None

def select_position_by_click():
    print("\n👉 Di chuột đến vùng cần chọn rồi **click chuột trái** để chọn tọa độ.")
    pos = None

    def on_click(x, y, button, pressed):
        nonlocal pos
        if pressed and str(button) == 'Button.left':
            pos = (x, y)
            print(f"[📍] Vị trí đã chọn: {pos}")
            return False  # stop listener

    with mouse.Listener(on_click=on_click) as listener:
        listener.join()

    return pos

def register_hotkey():
    print("\n👉 Nhập phím tắt muốn dùng (ví dụ: alt+a, ctrl+shift+x, zx):")
    hotkey = input("Hotkey: ").lower().strip()
    return hotkey

def main():
    print("=== 🖱️ Gán phím tắt cho click chuột (hotkey fix) ===")

    config = load_config()
    if config:
        print(f"[⚙️] Cấu hình sẵn có: Hotkey = {config['hotkey']}, Tọa độ = {tuple(config['pos'])}")
        choice = input("Bạn có muốn chọn lại vị trí/phím mới không? (y/n): ").lower()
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

    print(f"\n🚀 Khi bạn nhấn '{hotkey}', chương trình sẽ click vào vị trí {pos}.")
    print("Nhấn ESC để thoát.\n")

    # ✅ Dùng add_hotkey để hỗ trợ tổ hợp phím
    keyboard.add_hotkey(hotkey, lambda: pyautogui.click(pos[0], pos[1]))
    keyboard.wait('esc')

    print("[🛑] Đã thoát chương trình.")

if __name__ == "__main__":
    main()
