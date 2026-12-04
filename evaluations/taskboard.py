"""Small real domain function for isolated, dependency-free skill evaluations."""


def select_tasks(tasks, *, status=None, limit=20):
    """Return matching tasks in input order without mutating the input.

    Task dictionaries must have id, title and status. Accepted status values are
    open and closed. limit must be a positive integer (bool is not an integer
    for this contract). Return a list of the original matching dictionaries.
    """
    if isinstance(limit, bool) or not isinstance(limit, int) or limit <= 0:
        raise ValueError('limit must be a positive integer')
    if status not in (None, 'open', 'closed'):
        raise ValueError('invalid status')
    selected = [task for task in tasks if status is None or task['status'] == status]
    return selected[:limit]
