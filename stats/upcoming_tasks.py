
from datetime import date

from models import Task, Subject


def get_upcoming_tasks(limit=10):
    today = date.today()

    # TaskとSubjectを結合して取得、期限切れの課題は除外する
    query = (
        Task
        .select(Task, Subject)
        .join(Subject)
        .where(Task.due_date >= today)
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
