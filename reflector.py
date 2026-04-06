import json
from memory import load_plan, save_plan

def mark_task_completed(day, task_index):

    plan_json = load_plan()
    plan = json.loads(plan_json)

    if day in plan and 0 <= task_index < len(plan[day]):
        plan[day][task_index]["status"] = "completed"

    save_plan(json.dumps(plan, indent=4))
    return plan
def reflect_progress(completed, total):

    if completed == total:
        return "🔥 Excellent! You completed all tasks."

    elif completed >= total/2:
        return "👍 Good progress. Try finishing the remaining tasks."

    else:
        return "⚠️ You are falling behind. Consider adjusting your schedule."