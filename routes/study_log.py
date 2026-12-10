from flask import Blueprint, render_template, request, redirect, url_for
from models import StudyLog, Subject
from datetime import datetime

# Blueprintの作成
study_log_bp = Blueprint('study_log', __name__, url_prefix='/study_logs')


@study_log_bp.route('/')
def list():
    logs = StudyLog.select().order_by(StudyLog.study_date.desc())
    return render_template('study_log_list.html', title='勉強記録一覧', items=logs)


@study_log_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        subject_id = request.form['subject_id']
        study_date = datetime.strptime(request.form['study_date'], '%Y-%m-%d').date()
        minutes = request.form['minutes']
        memo = request.form['memo']
        StudyLog.create(subject=subject_id, study_date=study_date, minutes=minutes, memo=memo)
        return redirect(url_for('study_log.list'))

    subjects = Subject.select()
    return render_template('study_log_add.html', subjects=subjects)


@study_log_bp.route('/edit/<int:log_id>', methods=['GET', 'POST'])
def edit(log_id):
    log = StudyLog.get_or_none(StudyLog.id == log_id)
    if not log:
        return redirect(url_for('study_log.list'))

    if request.method == 'POST':
        log.subject = request.form['subject_id']
        log.study_date = datetime.strptime(request.form['study_date'], '%Y-%m-%d').date()
        log.minutes = request.form['minutes']
        log.memo = request.form['memo']
        log.save()
        return redirect(url_for('study_log.list'))

    subjects = Subject.select()
    return render_template('study_log_edit.html', log=log, subjects=subjects)
