from datetime import date, timedelta

from flask import Flask, render_template
from peewee import fn, JOIN

from models import initialize_database, Subject, Task, StudyLog
from routes import blueprints

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)


@app.route('/')
def index():
    today = date.today()

    # ① 科目別の勉強時間の合計(棒グラフ)
    total = fn.SUM(StudyLog.minutes)
    q = (StudyLog.select(Subject.name, total.alias('total'))
         .join(Subject).group_by(Subject.id, Subject.name).order_by(total.desc()))
    study_by_subject = [{'subject': r.subject.name, 'minutes': r.total} for r in q]

    # ② 科目ごとの課題数と単位数(表)
    q = (Subject.select(Subject.name, Subject.credits, fn.COUNT(Task.id).alias('n'))
         .join(Task, JOIN.LEFT_OUTER)
         .group_by(Subject.id, Subject.name, Subject.credits).order_by(Subject.id))
    subject_overview = [{'subject': r.name, 'credits': r.credits, 'task_count': r.n} for r in q]

    # ③ 締切が近い課題(今日以降、近い順)
    q = (Task.select(Task, Subject).join(Subject)
         .where(Task.due_date >= today).order_by(Task.due_date).limit(10))
    upcoming_tasks = [{'title': t.title, 'subject': t.subject.name,
                       'due_date': t.due_date, 'days_left': (t.due_date - today).days}
                      for t in q]

    # ④ 直近30日の日別の勉強時間(折れ線グラフ。記録のない日は0分)
    start = today - timedelta(days=29)
    q = (StudyLog.select(StudyLog.study_date, fn.SUM(StudyLog.minutes).alias('total'))
         .where(StudyLog.study_date >= start).group_by(StudyLog.study_date))
    by_day = {r.study_date: r.total for r in q}
    daily_study = [{'date': (start + timedelta(days=i)).strftime('%m/%d'),
                    'minutes': by_day.get(start + timedelta(days=i), 0)}
                   for i in range(30)]

    return render_template('index.html',
                           study_by_subject=study_by_subject,
                           subject_overview=subject_overview,
                           upcoming_tasks=upcoming_tasks,
                           daily_study=daily_study)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)