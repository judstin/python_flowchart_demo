"""Sample script for generating a flowchart with PyFlowchart.

Run inside the dev container:
    pyflowchart main.py
"""


def plan_day(temperature_f, is_raining, tasks):
    completed_tasks = []
    score = 0

    if is_raining:
        outfit = "rain jacket"
    elif temperature_f < 50:
        outfit = "coat"
    else:
        outfit = "light layers"

    for task in tasks:
        if task == "walk":
            if is_raining:
                completed_tasks.append("indoor workout")
                score += 1
            else:
                completed_tasks.append("walk")
                score += 2
        elif task == "shop":
            completed_tasks.append("buy groceries")
            score += 2
        else:
            completed_tasks.append(f"review {task}")
            score += 1

    if score >= 5:
        summary = "productive day"
    else:
        summary = "light day"

    return {
        "outfit": outfit,
        "completed_tasks": completed_tasks,
        "summary": summary,
    }


if __name__ == "__main__":
    day_plan = plan_day(temperature_f=62, is_raining=False, tasks=["walk", "shop", "email"])
    print(day_plan)