from peewee import Model, ForeignKeyField, DateField, IntegerField, CharField
from .db import db
from .subject import Subject

class StudyLog(Model):
    subject = ForeignKeyField(Subject, backref='study_logs')
    study_date = DateField()
    minutes = IntegerField()
    memo = CharField(default='')

    class Meta:
        database = db
