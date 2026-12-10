from .user import user_bp
from .subject import subject_bp
from .task import task_bp
from .study_log import study_log_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  subject_bp,
  task_bp,
  study_log_bp
]
