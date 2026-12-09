from validation import is_valid_task_id, is_valid_title


def add_task(tasks: list[dict], title: str) -> dict | None:
    """Append a task dictionary if title is valid and return it; else None."""
    if not is_valid_title(title):
        return None

    next_id = max((task["id"] for task in tasks), default=0) + 1
    task = {
        "id": next_id,
        "title": title.strip(),
        "completed": False,
    }
    tasks.append(task)
    return task


def mark_task_complete(tasks: list[dict], task_id) -> bool:
    """Set completed=True for matching task_id; return True if found."""
    if not is_valid_task_id(task_id):
        return False

    target_id = int(task_id)
    for task in tasks:
        if task["id"] == target_id:
            task["completed"] = True
            return True
    return False


def get_pending_tasks(tasks: list[dict]) -> list[dict]:
    """Return all tasks where completed is False."""
    return [task for task in tasks if not task.get("completed", False)]


def get_progress(tasks: list[dict]) -> tuple[int, int, float]:
    """Return (completed_count, total_count, completion_percentage)."""
    total = len(tasks)
    if total == 0:
        return (0, 0, 0.0)

    completed = sum(1 for task in tasks if task.get("completed", False))
    percentage = (completed / total) * 100
    return (completed, total, percentage)