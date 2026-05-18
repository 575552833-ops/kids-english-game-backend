#!/usr/bin/env python3
"""创建管理员用户"""
from app import create_app, db
from app.models import Admin

def create_admin():
    app = create_app('app.config.DevelopmentConfig')
    with app.app_context():
        username = input("请输入管理员用户名: ")
        password = input("请输入管理员密码: ")
        
        existing = Admin.query.filter_by(username=username).first()
        if existing:
            print(f"❌ 管理员 '{username}' 已存在")
            return
        
        admin = Admin(username=username)
        admin.set_password(password)
        db.session.add(admin)
        db.session.commit()
        print(f"✅ 管理员 '{username}' 创建成功")

if __name__ == '__main__':
    create_admin()
