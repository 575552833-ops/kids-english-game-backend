from app import db

class Word(db.Model):
    __tablename__ = 'words'
    
    id = db.Column(db.Integer, primary_key=True)
    level = db.Column(db.SmallInteger, nullable=False, unique=True)
    word = db.Column(db.String(50), nullable=False)
    meaning = db.Column(db.String(100), nullable=False)
    emoji = db.Column(db.String(20), nullable=True)
