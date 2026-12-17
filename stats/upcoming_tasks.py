
from datetime import date

from models import Task, Subject


def get_upcoming_tasks(limit=10):
    today = date.today()

    # TaskとSubjectを結合して締切日の近い順に取得
    query = (
        Task
        .select(Task, Subject)
        .join(Subject)
        .order_by(Task.due_date.asc())
        .limit(limit)
    )

    tasks = []

    for task in query:
        days_left = (task.due_date - today).days

        tasks.append({
            "title": task.title,
            "subject": task.subject.name,
            "due_date": task.due_date,
            "days_left": days_left
        })

    return tasks
