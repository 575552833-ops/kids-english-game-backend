#!/usr/bin/env python3
"""导入100个关卡单词数据"""
from app import create_app, db
from app.models import Word

WORDS_DATA = [
    {"level": 0, "word": "FISH", "meaning": "鱼", "emoji": "🐟"},
    {"level": 1, "word": "BIRD", "meaning": "鸟", "emoji": "🐦"},
    {"level": 2, "word": "FOX", "meaning": "狐狸", "emoji": "🦊"},
    {"level": 3, "word": "FROG", "meaning": "青蛙", "emoji": "🐸"},
    {"level": 4, "word": "LION", "meaning": "狮子", "emoji": "🦁"},
    {"level": 5, "word": "DUCK", "meaning": "鸭子", "emoji": "🦆"},
    {"level": 6, "word": "CRAB", "meaning": "螃蟹", "emoji": "🦀"},
    {"level": 7, "word": "WOLF", "meaning": "狼", "emoji": "🐺"},
    {"level": 8, "word": "GOAT", "meaning": "山羊", "emoji": "🐐"},
    {"level": 9, "word": "LAMB", "meaning": "小羊", "emoji": "🐑"},
    {"level": 10, "word": "BUG", "meaning": "虫子", "emoji": "🐛"},
    {"level": 11, "word": "PIG", "meaning": "猪", "emoji": "🐷"},
    {"level": 12, "word": "HAWK", "meaning": "老鹰", "emoji": "🦅"},
    {"level": 13, "word": "SEAL", "meaning": "海豹", "emoji": "🦭"},
    {"level": 14, "word": "SWAN", "meaning": "天鹅", "emoji": "🦢"},
    {"level": 15, "word": "WORM", "meaning": "蚯蚓", "emoji": "🪱"},
    {"level": 16, "word": "SHARK", "meaning": "鲨鱼", "emoji": "🦈"},
    {"level": 17, "word": "WHALE", "meaning": "鲸鱼", "emoji": "🐋"},
    {"level": 18, "word": "DOLPHIN", "meaning": "海豚", "emoji": "🐬"},
    {"level": 19, "word": "OCTOPUS", "meaning": "章鱼", "emoji": "🐙"},
    {"level": 20, "word": "SQUID", "meaning": "鱿鱼", "emoji": "🦑"},
    {"level": 21, "word": "SHRIMP", "meaning": "虾", "emoji": "🦐"},
    {"level": 22, "word": "CLAM", "meaning": "蛤蜊", "emoji": "🦪"},
    {"level": 23, "word": "LOBSTER", "meaning": "龙虾", "emoji": "🦞"},
    {"level": 24, "word": "TURTLE", "meaning": "海龟", "emoji": "🐢"},
    {"level": 25, "word": "CORAL", "meaning": "珊瑚", "emoji": "🪸"},
    {"level": 26, "word": "TIGER", "meaning": "老虎", "emoji": "🐯"},
    {"level": 27, "word": "ELEPHANT", "meaning": "大象", "emoji": "🐘"},
    {"level": 28, "word": "GIRAFFE", "meaning": "长颈鹿", "emoji": "🦒"},
    {"level": 29, "word": "ZEBRA", "meaning": "斑马", "emoji": "🦓"},
    {"level": 30, "word": "MONKEY", "meaning": "猴子", "emoji": "🐒"},
    {"level": 31, "word": "PANDA", "meaning": "熊猫", "emoji": "🐼"},
    {"level": 32, "word": "KANGAROO", "meaning": "袋鼠", "emoji": "🦘"},
    {"level": 33, "word": "HIPPO", "meaning": "河马", "emoji": "🦛"},
    {"level": 34, "word": "RHINO", "meaning": "犀牛", "emoji": "🦏"},
    {"level": 35, "word": "CAMEL", "meaning": "骆驼", "emoji": "🐪"},
    {"level": 36, "word": "SNAKE", "meaning": "蛇", "emoji": "🐍"},
    {"level": 37, "word": "CROCODILE", "meaning": "鳄鱼", "emoji": "🐊"},
    {"level": 38, "word": "PEACOCK", "meaning": "孔雀", "emoji": "🦚"},
    {"level": 39, "word": "OSTRICH", "meaning": "鸵鸟", "emoji": "🦤"},
    {"level": 40, "word": "PENGUIN", "meaning": "企鹅", "emoji": "🐧"},
    {"level": 41, "word": "HORSE", "meaning": "马", "emoji": "🐴"},
    {"level": 42, "word": "DONKEY", "meaning": "驴", "emoji": "🫏"},
    {"level": 43, "word": "SHEEP", "meaning": "绵羊", "emoji": "🐑"},
    {"level": 44, "word": "ROOSTER", "meaning": "公鸡", "emoji": "🐓"},
    {"level": 45, "word": "CHICKEN", "meaning": "母鸡", "emoji": "🐔"},
    {"level": 46, "word": "TURKEY", "meaning": "火鸡", "emoji": "🦃"},
    {"level": 47, "word": "EAGLE", "meaning": "鹰", "emoji": "🦅"},
    {"level": 48, "word": "DOVE", "meaning": "鸽子", "emoji": "🕊️"},
    {"level": 49, "word": "PARROT", "meaning": "鹦鹉", "emoji": "🦜"},
    {"level": 50, "word": "FLAMINGO", "meaning": "火烈鸟", "emoji": "🦩"},
    {"level": 51, "word": "PELICAN", "meaning": "鹈鹕", "emoji": "🦆"},
    {"level": 52, "word": "HERON", "meaning": "苍鹭", "emoji": "🪶"},
    {"level": 53, "word": "PUFFIN", "meaning": "海鹦", "emoji": "🐦"},
    {"level": 54, "word": "BUTTERFLY", "meaning": "蝴蝶", "emoji": "🦋"},
    {"level": 55, "word": "LADYBUG", "meaning": "瓢虫", "emoji": "🐞"},
    {"level": 56, "word": "SPIDER", "meaning": "蜘蛛", "emoji": "🕷️"},
    {"level": 57, "word": "SCORPION", "meaning": "蝎子", "emoji": "🦂"},
    {"level": 58, "word": "MOLE", "meaning": "鼹鼠", "emoji": "🐭"},
    {"level": 59, "word": "HAMSTER", "meaning": "仓鼠", "emoji": "🐹"},
    {"level": 60, "word": "SNAIL", "meaning": "蜗牛", "emoji": "🐌"},
    {"level": 61, "word": "SLUG", "meaning": "蛞蝓", "emoji": "🐌"},
    {"level": 62, "word": "DRAGONFLY", "meaning": "蜻蜓", "emoji": "🪰"},
    {"level": 63, "word": "APPLE", "meaning": "苹果", "emoji": "🍎"},
    {"level": 64, "word": "BANANA", "meaning": "香蕉", "emoji": "🍌"},
    {"level": 65, "word": "ORANGE", "meaning": "橙子", "emoji": "🍊"},
    {"level": 66, "word": "GRAPE", "meaning": "葡萄", "emoji": "🍇"},
    {"level": 67, "word": "STRAWBERRY", "meaning": "草莓", "emoji": "🍓"},
    {"level": 68, "word": "WATERMELON", "meaning": "西瓜", "emoji": "🍉"},
    {"level": 69, "word": "PINEAPPLE", "meaning": "菠萝", "emoji": "🍍"},
    {"level": 70, "word": "CHERRY", "meaning": "樱桃", "emoji": "🍒"},
    {"level": 71, "word": "PEACH", "meaning": "桃子", "emoji": "🍑"},
    {"level": 72, "word": "COCONUT", "meaning": "椰子", "emoji": "🥥"},
    {"level": 73, "word": "CARROT", "meaning": "胡萝卜", "emoji": "🥕"},
    {"level": 74, "word": "TOMATO", "meaning": "番茄", "emoji": "🍅"},
    {"level": 75, "word": "BROCCOLI", "meaning": "西兰花", "emoji": "🥦"},
    {"level": 76, "word": "CORN", "meaning": "玉米", "emoji": "🌽"},
    {"level": 77, "word": "PUMPKIN", "meaning": "南瓜", "emoji": "🎃"},
    {"level": 78, "word": "BREAD", "meaning": "面包", "emoji": "🍞"},
    {"level": 79, "word": "CAKE", "meaning": "蛋糕", "emoji": "🍰"},
    {"level": 80, "word": "COOKIE", "meaning": "饼干", "emoji": "🍪"},
    {"level": 81, "word": "CANDY", "meaning": "糖果", "emoji": "🍬"},
    {"level": 82, "word": "CHOCOLATE", "meaning": "巧克力", "emoji": "🍫"},
    {"level": 83, "word": "ICECREAM", "meaning": "冰淇淋", "emoji": "🍦"},
    {"level": 84, "word": "PIZZA", "meaning": "披萨", "emoji": "🍕"},
    {"level": 85, "word": "HAMBURGER", "meaning": "汉堡", "emoji": "🍔"},
    {"level": 86, "word": "SUN", "meaning": "太阳", "emoji": "☀️"},
    {"level": 87, "word": "MOON", "meaning": "月亮", "emoji": "🌙"},
    {"level": 88, "word": "STAR", "meaning": "星星", "emoji": "⭐"},
    {"level": 89, "word": "CLOUD", "meaning": "云", "emoji": "☁️"},
    {"level": 90, "word": "RAINBOW", "meaning": "彩虹", "emoji": "🌈"},
    {"level": 91, "word": "FLOWER", "meaning": "花", "emoji": "🌸"},
    {"level": 92, "word": "TREE", "meaning": "树", "emoji": "🌳"},
    {"level": 93, "word": "SHELL", "meaning": "贝壳", "emoji": "🐚"},
    {"level": 94, "word": "LEAF", "meaning": "叶子", "emoji": "🍃"},
    {"level": 95, "word": "MUSHROOM", "meaning": "蘑菇", "emoji": "🍄"},
    {"level": 96, "word": "HOUSE", "meaning": "房子", "emoji": "🏠"},
    {"level": 97, "word": "BOOK", "meaning": "书", "emoji": "📚"},
    {"level": 98, "word": "BALL", "meaning": "球", "emoji": "⚽"},
    {"level": 99, "word": "PEN", "meaning": "笔", "emoji": "🖊️"},
]

def seed_words():
    app = create_app('app.config.DevelopmentConfig')
    with app.app_context():
        db.create_all()  # 自动建表
        print("开始导入单词数据...")
        count = 0
        for data in WORDS_DATA:
            existing = Word.query.filter_by(level=data["level"]).first()
            if not existing:
                word = Word(
                    level=data["level"],
                    word=data["word"],
                    meaning=data["meaning"],
                    emoji=data["emoji"]
                )
                db.session.add(word)
                count += 1
        db.session.commit()
        print(f"✅ 成功导入 {count} 个单词（共 {len(WORDS_DATA)} 个）")

if __name__ == '__main__':
    seed_words()
