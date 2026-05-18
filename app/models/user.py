from app import db
from datetime import datetime

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    phone = db.Column(db.String(11), nullable=False, unique=True, index=True)
    nickname = db.Column(db.String(50), nullable=True)
    first_login_at = db.Column(db.DateTime, nullable=False, default=datetime.now)
    last_login_at = db.Column(db.DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    login_count = db.Column(db.Integer, nullable=False, default=1)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.now)
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.now, onupdate=datetime.now)
    
    # 关系
    progress = db.relationship('GameProgress', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    login_logs = db.relationship('LoginLog', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'phone': self.phone[:3] + '****' + self.phone[-4:],
            'nickname': self.nickname,
            'first_login_at': self.first_login_at.isoformat() if self.first_login_at else None,
            'last_login_at': self.last_login_at.isoformat() if self.last_login_at else None,
            'login_count': self.login_count
        }
