import os
import random

current_path = os.path.abspath('./')
current_dir = os.listdir()

print(current_path)


for file in current_dir:
    if file != 'app.py':
        if not os.path.isdir(file):
            os.rename(file, f"fortnite-{random.randint(1,1000)}.mp4")