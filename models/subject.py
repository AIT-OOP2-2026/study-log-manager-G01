from peewee import Model, CharField, IntegerField
from .db import db

class Subject(Model):
    name = CharField()
    teacher = CharField()
    credits = IntegerField()

    class Meta:
        database = db
