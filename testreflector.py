from reflector import mark_task_completed
from memory import load_plan
import json

# Mark first task of Day 1 completed
updated_plan = mark_task_completed("Day 1", 0)

print(json.dumps(updated_plan, indent=4))