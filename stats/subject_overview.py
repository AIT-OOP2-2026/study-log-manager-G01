from peewee import fn, JOIN
from models import Subject, Task


def get_subject_overview() -> list[dict]:
    """科目ごとの課題数と単位数を返す。課題が0件の科目も含める。

    例: [{'subject': '数学', 'credits': 2, 'task_count': 3}, ...]
    """
    query = (
        Subject
        .select(
            Subject.name,
            Subject.credits,
            fn.COUNT(Task.id).alias('task_count'),
        )
        .join(Task, JOIN.LEFT_OUTER)
        .group_by(Subject.id, Subject.name, Subject.credits)
        .order_by(Subject.id)
    )
    return [
        {
            'subject': row.name,
            'credits': row.credits,
            'task_count': row.task_count,
        }
        for row in query
    ]
