from peewee import SqliteDatabase
from .db import db
from .user import User
from .subject import Subject
from .task import Task
from .study_log import StudyLog

# モデルのリストを定義しておくと、後でまとめて登録しやすくなります
# (Subject を参照する Task / StudyLog は Subject より後ろに置く)
MODELS = [
    User,
    Subject,
    Task,
    StudyLog,
]

# データベースの初期化関数
def initialize_database():
    db.connect()
    db.create_tables(MODELS, safe=True)
    # 既存のDBには due_time 列が無いので、足りなければ追加する
    if 'due_time' not in [c.name for c in db.get_columns('task')]:
        db.execute_sql('ALTER TABLE task ADD COLUMN due_time TIME NULL')
    db.close()