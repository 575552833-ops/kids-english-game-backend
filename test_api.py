#!/usr/bin/env python3
"""API 冒烟测试"""
import sys, json
sys.path.insert(0, '.')
from app import create_app

app = create_app('app.config.DevelopmentConfig')
client = app.test_client()

def test(name, resp):
    data = resp.get_json()
    code = resp.status_code
    marker = '✅' if code == 200 else '❌'
    print(f'{marker} {name}: {code}')
    return data

print('=== API 冒烟测试 ===\n')

# 1. 登录
resp = client.post('/api/auth/login', json={'phone': '13800138000'}, content_type='application/json')
d1 = test('登录', resp)
token = d1['data']['token'] if d1 else ''

# 2. 用户信息
resp = client.get('/api/auth/profile', headers={'Authorization': f'Bearer {token}'})
d2 = test('用户信息', resp)

# 3. 获取关卡0的单词选项
resp = client.get(f'/api/game/words?level=0', headers={'Authorization': f'Bearer {token}'})
d3 = test('关卡单词(level=0)', resp)
if d3 and d3.get('data'):
    d = d3['data']
    opts = d.get('options', [])
    correct = [o for o in opts if o.get('is_correct')]
    print(f'   意思: {d["meaning"]} {d["emoji"]}')
    print(f'   共 {len(opts)} 个选项, 正确答案: {correct[0]["word"] if correct else "?"}')

# 4. 进度（空）
resp = client.get('/api/game/progress', headers={'Authorization': f'Bearer {token}'})
d4 = test('进度查询(空)', resp)
if d4 and d4.get('data') is not None:
    print(f'   已通关: {len(d4["data"]["progress_detail"])} 关, 当前关卡: {d4["data"]["current_level"]}')

# 5. 提交进度
resp = client.post('/api/game/progress',
    json={'level': 0, 'word': 'FISH'},
    headers={'Authorization': f'Bearer {token}'},
    content_type='application/json')
d5 = test('提交进度(level=0)', resp)

# 6. 进度（有1关）
resp = client.get('/api/game/progress', headers={'Authorization': f'Bearer {token}'})
d6 = test('进度查询(1关)', resp)
if d6 and d6.get('data'):
    print(f'   已通关: {len(d6["data"]["progress_detail"])} 关, 当前关卡: {d6["data"]["current_level"]}')

# 7. 用户隔离
resp2 = client.post('/api/auth/login', json={'phone': '13900139000'}, content_type='application/json')
d7 = test('第二个用户登录', resp2)
token2 = d7['data']['token'] if d7 else ''
resp = client.get('/api/game/progress', headers={'Authorization': f'Bearer {token2}'})
d8 = test('用户2进度(应空)', resp)
if d8 and d8.get('data') is not None:
    n = len(d8['data']['progress_detail'])
    print(f'   用户2已通关: {n} 关 (隔离正确✅)' if n == 0 else f'   用户2已通关: {n} 关 ❌')

print('\n=== 全部完成 ===')
