from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from dotenv import load_dotenv
import os

# 加载环境变量
load_dotenv()

# 初始化扩展（不绑定app）
db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app(config_class=None):
    # 优先级：参数 > 环境变量 FLASK_CONFIG > 默认 DevelopmentConfig
    if config_class is None:
        config_class = os.environ.get('FLASK_CONFIG', 'app.config.DevelopmentConfig')
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # 初始化扩展
    db.init_app(app)
    migrate.init_app(app, db)
    CORS(app, origins=app.config['CORS_ORIGINS'])
    jwt.init_app(app)
    
    # 注册蓝图
    from app.api.auth import bp as auth_bp
    from app.api.game import bp as game_bp
    from app.api.admin import bp as admin_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(game_bp, url_prefix='/api/game')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
    
    # 健康检查
    @app.route('/health')
    def health():
        return {'status': 'ok'}, 200
    
    return app
