from peewee import Model, ForeignKeyField, CharField, DateField, TimeField
from .db import db
from .subject import Subject

# 状態の選択肢(画面のプルダウンと共通で使う)
STATUSES = ['未着手', '作業中', '完了']

class Task(Model):
    subject = ForeignKeyField(Subject, backref='tasks')
    title = CharField()
    due_date = DateField()
    due_time = TimeField(null=True)  # 締切の時刻(省略可)
    status = CharField(default='未着手')

    class Meta:
        database = db