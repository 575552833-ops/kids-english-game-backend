"""Gunicorn configuration for production"""
import multiprocessing
import os

# 绑定地址 - Render.com 使用 $PORT 环境变量
bind = f"0.0.0.0:{os.environ.get('PORT', 5000)}"

# Worker 数量（CPU核心数 * 2 + 1）
workers = multiprocessing.cpu_count() * 2 + 1

# Worker 类型
worker_class = 'sync'

# 超时时间（秒）
timeout = 120
keepalive = 5

# 日志
accesslog = '/var/log/gunicorn/access.log'
errorlog = '/var/log/gunicorn/error.log'
loglevel = 'info'

# 进程名称
proc_name = 'kids-game-backend'

# 最大请求数（防止内存泄漏）
max_requests = 1000
max_requests_jitter = 50
