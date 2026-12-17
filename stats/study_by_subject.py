from peewee import fn
from models import Subject, StudyLog


def get_study_by_subject() -> list[dict]:
    """科目ごとの勉強時間(分)の合計を、多い順に返す。

    例: [{'subject': '数学', 'minutes': 320}, ...]
    勉強記録が1件もない科目は含まれない。
    """
    total = fn.SUM(StudyLog.minutes)
    query = (
        StudyLog
        .select(Subject.name, total.alias('total_minutes'))
        .join(Subject)
        .group_by(Subject.id, Subject.name)
        .order_by(total.desc())
    )
    return [
        {'subject': row.subject.name, 'minutes': row.total_minutes}
        for row in query
    ]
