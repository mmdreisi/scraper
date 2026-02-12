import os

CHECKPOINT_FILE = 'data/checkpoint.txt'

def save_checkpoint(page_number):
    with open(CHECKPOINT_FILE, 'w') as f:
        f.write(str(page_number))

def load_checkpoint():
    if os.path.exists(CHECKPOINT_FILE):
        with open(CHECKPOINT_FILE, 'r') as f:
            content = f.read().strip()
            return int(content)
    else :
        return 1
