from flask import Blueprint, render_template, request, redirect, url_for
from models import Task, Subject
from models.task import STATUSES
from datetime import datetime

# Blueprintの作成
task_bp = Blueprint('task', __name__, url_prefix='/tasks')


@task_bp.route('/')
def list():
    tasks = Task.select().order_by(Task.due_date)
    return render_template('task_list.html', title='課題一覧', items=tasks)


@task_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        subject_id = request.form['subject_id']
        title = request.form['title']
        due_date = datetime.strptime(request.form['due_date'], '%Y-%m-%d').date()
        status = request.form['status']
        Task.create(subject=subject_id, title=title, due_date=due_date, status=status)
        return redirect(url_for('task.list'))

    subjects = Subject.select()
    return render_template('task_add.html', subjects=subjects, statuses=STATUSES)


@task_bp.route('/edit/<int:task_id>', methods=['GET', 'POST'])
def edit(task_id):
    task = Task.get_or_none(Task.id == task_id)
    if not task:
        return redirect(url_for('task.list'))

    if request.method == 'POST':
        task.subject = request.form['subject_id']
        task.title = request.form['title']
        task.due_date = datetime.strptime(request.form['due_date'], '%Y-%m-%d').date()
        task.status = request.form['status']
        task.save()
        return redirect(url_for('task.list'))

    subjects = Subject.select()
    return render_template('task_edit.html', task=task, subjects=subjects, statuses=STATUSES)
