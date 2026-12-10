from .user import user_bp
from .product import product_bp
from .order import order_bp
from .study_log import study_log_bp

# Blueprintをリストとしてまとめる
blueprints = [
  user_bp,
  product_bp,
  order_bp,
  study_log_bp
]