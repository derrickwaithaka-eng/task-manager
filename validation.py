def is_valid_title(title: str) -> bool:
    """Return True when title is a non-empty string after trimming spaces."""
    return isinstance(title, str) and len(title.strip()) > 0


def is_valid_task_id(task_id) -> bool:
    """Return True when task_id converts to a positive whole number."""
    try:
        return int(task_id) > 0
    except (ValueError, TypeError):
        return False