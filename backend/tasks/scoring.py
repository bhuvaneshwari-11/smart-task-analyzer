from datetime import datetime, date

def calculate_priority(task, now=None, weights=None):
    """
    Calculate a priority score for a single task.
    Returns (score, explanation).

    urgency (due date)
    importance (1–10)
    effort (lower is better)
    """
    if now is None:
        now = date.today()

    # default weights
    if weights is None:
        weights = {
            "urgency": 0.5,
            "importance": 0.35,
            "effort": 0.15
        }

    # --- Parse fields safely ---
    due_date_str = task.get("due_date")
    importance = int(task.get("importance", 1))
    estimated_hours = int(task.get("estimated_hours", 1))

    # --- Urgency score ---
    urgency_score = 1
    try:
        if due_date_str:
            due = datetime.strptime(due_date_str, "%Y-%m-%d").date()
            days = (due - now).days

            if days < 0:
                urgency_score = 10
            elif days <= 1:
                urgency_score = 10
            elif days <= 7:
                urgency_score = 9
            elif days <= 14:
                urgency_score = 7
            elif days <= 30:
                urgency_score = 5
            else:
                urgency_score = 3
        else:
            urgency_score = 1
    except:
        urgency_score = 1

    # importance (1–10)
    importance_score = max(1, min(10, importance))

    # effort (lower hours → higher score)
    if estimated_hours <= 1:
        effort_score = 10
    elif estimated_hours <= 3:
        effort_score = 8
    elif estimated_hours <= 6:
        effort_score = 6
    elif estimated_hours <= 12:
        effort_score = 4
    else:
        effort_score = 2

    # Weighted final score
    score = (
        urgency_score * weights["urgency"] +
        importance_score * weights["importance"] +
        effort_score * weights["effort"]
    ) * 2.5

    explanation = (
        f"Urgency={urgency_score}, "
        f"Importance={importance_score}, "
        f"Effort={effort_score}"
    )

    return round(score), explanation
