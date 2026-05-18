from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import User, GameProgress, Word
from datetime import datetime
import random

bp = Blueprint('game', __name__)

@bp.route('/progress', methods=['GET'])
@jwt_required()
def get_progress():
    user_id = get_jwt_identity()
    user = User.query.get_or_404(int(user_id))
    
    # 获取所有已完成关卡
    progress_list = GameProgress.query.filter_by(user_id=user.id).all()
    completed_levels = [p.level for p in progress_list]
    
    # 获取当前关卡（最大已完成关卡+1）
    current_level = max(completed_levels) + 1 if completed_levels else 0
    
    return jsonify({
        "code": 0,
        "data": {
            "completed_levels": completed_levels,
            "current_level": current_level,
            "total_levels": 100,
            "progress_detail": [p.to_dict() for p in progress_list]
        }
    })

@bp.route('/progress', methods=['POST'])
@jwt_required()
def save_progress():
    user_id = get_jwt_identity()
    user = User.query.get_or_404(int(user_id))
    data = request.get_json()
    
    level = data.get('level')
    word = data.get('word')
    
    if level is None or not word:
        return jsonify({"code": 400, "message": "参数错误"}), 400
    
    # 插入或更新进度
    progress = GameProgress.query.filter_by(user_id=user.id, level=level).first()
    if progress:
        progress.word = word
        progress.completed_at = datetime.now()
    else:
        progress = GameProgress(user_id=user.id, level=level, word=word, completed_at=datetime.now())
        db.session.add(progress)
    
    db.session.commit()
    
    return jsonify({"code": 0, "message": "ok"})

@bp.route('/words', methods=['GET'])
@jwt_required()
def get_words():
    """返回指定关卡的4个选项（1个正确答案 + 3个随机干扰项）"""
    level_str = request.args.get('level', '0')
    try:
        level = int(level_str)
    except ValueError:
        level = 0
    
    # 正确答案
    correct = Word.query.filter_by(level=level).first()
    if not correct:
        return jsonify({"code": 404, "message": "关卡不存在"}), 404
    
    # 3个随机干扰项（排除当前level）
    wrong_words = Word.query.filter(Word.level != level).order_by(db.func.random()).limit(3).all()
    
    # 合并并打乱顺序
    options = [{"word": correct.word, "meaning": correct.meaning, "emoji": correct.emoji, "is_correct": True}]
    for w in wrong_words:
        options.append({"word": w.word, "meaning": w.meaning, "emoji": w.emoji, "is_correct": False})
    
    random.shuffle(options)
    
    return jsonify({
        "code": 0,
        "data": {
            "level": level,
            "word": correct.word,
            "meaning": correct.meaning,
            "emoji": correct.emoji,
            "options": options
        }
    })
