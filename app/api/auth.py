from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app import db
from app.models import User, LoginLog
from datetime import datetime
import re

bp = Blueprint('auth', __name__)

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    phone = data.get('phone', '').strip()
    
    # 验证手机号格式
    if not re.match(r'^1[3-9]\d{9}$', phone):
        return jsonify({"code": 400, "message": "手机号格式不正确"}), 400
    
    # 查找或创建用户
    user = User.query.filter_by(phone=phone).first()
    now = datetime.now()
    
    if not user:
        user = User(phone=phone, first_login_at=now, last_login_at=now, login_count=1)
        db.session.add(user)
    else:
        user.last_login_at = now
        user.login_count += 1
    
    db.session.commit()
    
    # 记录登录日志
    log = LoginLog(
        user_id=user.id,
        login_at=now,
        ip_address=request.remote_addr,
        user_agent=request.headers.get('User-Agent', '')
    )
    db.session.add(log)
    db.session.commit()
    
    # 生成JWT
    access_token = create_access_token(identity=str(user.id))
    
    return jsonify({
        "code": 0,
        "data": {
            "token": access_token,
            "user": user.to_dict()
        }
    })

@bp.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    user_id = get_jwt_identity()
    user = User.query.get_or_404(int(user_id))
    
    # 统计已完成关卡数
    from app.models import GameProgress
    completed_levels = GameProgress.query.filter_by(user_id=user.id).count()
    
    user_data = user.to_dict()
    user_data['completed_levels'] = completed_levels
    
    return jsonify({"code": 0, "data": user_data})
