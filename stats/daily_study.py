
from datetime import date, timedelta

from peewee import fn

from models import StudyLog


def get_daily_study():
    today = date.today()
    start_date = today - timedelta(days=29)

    # 日付ごとに勉強時間を合計する
    query = (
        StudyLog
        .select(
            StudyLog.study_date,
            fn.SUM(StudyLog.minutes).alias("total_minutes")
        )
        .where(
            (StudyLog.study_date >= start_date) &
            (StudyLog.study_date <= today)
        )
        .group_by(StudyLog.study_date)
        .order_by(StudyLog.study_date)
    )

    # SQLで集計した結果を辞書にする
    study_data = {
        row.study_date: row.total_minutes
        for row in query
    }

    # 30日分の日付を作成する
    # 記録がない日は0分にする
    result = []

    for i in range(30):
        current_date = start_date + timedelta(days=i)

        result.append({
            "date": current_date.strftime("%m/%d"),
            "minutes": study_data.get(current_date, 0)
        })

    return result
