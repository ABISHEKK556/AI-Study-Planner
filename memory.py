import json
import os

MEMORY_FILE = "data/memory.json"

def save_plan(plan_json):
    with open(MEMORY_FILE, "w") as f:
        f.write(plan_json)

def load_plan():
    if not os.path.exists(MEMORY_FILE):
        return None
    
    with open(MEMORY_FILE, "r") as f:
        return f.read()

def clear_memory():
    if os.path.exists(MEMORY_FILE):
        os.remove(MEMORY_FILE)