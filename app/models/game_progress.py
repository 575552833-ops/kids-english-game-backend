from app import db
from datetime import datetime

class GameProgress(db.Model):
    __tablename__ = 'game_progress'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False, index=True)
    level = db.Column(db.SmallInteger, nullable=False)
    word = db.Column(db.String(50), nullable=False)
    completed_at = db.Column(db.DateTime, nullable=False, default=datetime.now)
    
    __table_args__ = (
        db.UniqueConstraint('user_id', 'level', name='uk_user_level'),
        db.Index('idx_completed_at', 'completed_at'),
    )
    
    def to_dict(self):
        return {
            'level': self.level,
            'word': self.word,
            'completed_at': self.completed_at.isoformat()
        }
