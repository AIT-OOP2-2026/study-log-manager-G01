from peewee import Model, ForeignKeyField, CharField, DateField
from .db import db
from .subject import Subject

# 状態の選択肢(画面のプルダウンと共通で使う)
STATUSES = ['未着手', '作業中', '完了']

class Task(Model):
    subject = ForeignKeyField(Subject, backref='tasks')
    title = CharField()
    due_date = DateField()
    status = CharField(default='未着手')

    class Meta:
        database = db
