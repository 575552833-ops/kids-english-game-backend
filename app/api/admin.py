from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import User, GameProgress, LoginLog, Admin
from datetime import datetime, timedelta

bp = Blueprint('admin', __name__)

@bp.route('/login', methods=['POST'])
def admin_login():
    data = request.get_json()
    username = data.get('username', '')
    password = data.get('password', '')
    
    admin = Admin.query.filter_by(username=username).first()
    if not admin or not admin.check_password(password):
        return jsonify({"code": 401, "message": "用户名或密码错误"}), 401
    
    return jsonify({
        "code": 0,
        "data": {
            "username": admin.username,
            "created_at": admin.created_at.isoformat()
        }
    })

@bp.route('/statistics', methods=['GET'])
@jwt_required()
def get_statistics():
    # 总用户数
    total_users = User.query.count()
    
    # 总登录次数
    total_logins = LoginLog.query.count()
    
    # 总完成关卡数
    total_levels = GameProgress.query.count()
    
    # 今日活跃用户
    today = datetime.now().date()
    active_today = LoginLog.query.filter(
        LoginLog.login_at >= today
    ).distinct(LoginLog.user_id).count()
    
    # 近7天活跃用户
    week_ago = datetime.now() - timedelta(days=7)
    active_7days = LoginLog.query.filter(
        LoginLog.login_at >= week_ago
    ).distinct(LoginLog.user_id).count()
    
    return jsonify({
        "code": 0,
        "data": {
            "total_users": total_users,
            "total_logins": total_logins,
            "total_levels_completed": total_levels,
            "active_today": active_today,
            "active_last_7days": active_7days
        }
    })

@bp.route('/users', methods=['GET'])
@jwt_required()
def get_users():
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    search = request.args.get('search', '')
    
    query = User.query
    if search:
        query = query.filter(User.phone.like(f'%{search}%'))
    
    pagination = query.paginate(page=page, per_page=per_page, error_out=False)
    users = pagination.items
    
    user_list = []
    for user in users:
        completed = GameProgress.query.filter_by(user_id=user.id).count()
        recent = GameProgress.query.filter_by(user_id=user.id).order_by(GameProgress.completed_at.desc()).limit(3).all()
        recent_words = ', '.join([p.word for p in recent])
        
        user_list.append({
            "id": user.id,
            "phone": user.phone[:3] + '****' + user.phone[-4:],
            "first_login_at": user.first_login_at.isoformat() if user.first_login_at else None,
            "last_login_at": user.last_login_at.isoformat() if user.last_login_at else None,
            "login_count": user.login_count,
            "completed_levels": completed,
            "recent_words": recent_words
        })
    
    return jsonify({
        "code": 0,
        "data": {
            "total": pagination.total,
            "page": page,
            "per_page": per_page,
            "users": user_list
        }
    })
