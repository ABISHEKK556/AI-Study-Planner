from planner import generate_plan
from memory import save_plan, load_plan
import json

goal = "Learn DSA Arrays and Linked List"
days = 5

plan = generate_plan(goal, days)

# Save to memory
save_plan(plan)

print("Saved Plan:\n")
print(load_plan())