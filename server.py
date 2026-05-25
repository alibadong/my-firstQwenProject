# -*- coding: utf-8 -*-
"""
个人介绍网页后端服务器
提供以下功能：
  1. 登录验证
  2. 读取/保存文字内容（data.json）
  3. 上传图片
  4. 静态文件服务（html、图片等）
"""

import os
import json
import uuid
from flask import Flask, request, jsonify, send_from_directory, send_file

app = Flask(__name__, static_folder='.', static_url_path='')

# ===== 配置 =====
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, 'data.json')
UPLOAD_DIR = os.path.join(BASE_DIR, 'uploads')

# 确保上传目录存在
os.makedirs(UPLOAD_DIR, exist_ok=True)

# 后台登录账号（简单演示，实际项目请用数据库 + 加密）
ADMIN_USER = 'admin'
ADMIN_PASS = '123456'


# ===== 默认数据 =====
DEFAULT_DATA = {
    "title": "你好，我是张同学 👋",
    "subtitle": "前端开发工程师 · 编程新手 · 持续学习中",
    "bio": "大家好！我是一名正在入门编程的大二学生。目前就读于某某大学计算机科学与技术专业，对前端开发充满热情。虽然我还是新手，但每天都在学习 HTML、CSS 和 JavaScript，希望未来能独立做出漂亮的网页应用。我相信坚持和热爱是最好的老师，期待在编程路上不断进步！",
    "avatar": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=300&h=300&fit=crop&crop=face",
    "avatar_file": "",
    "education": [
        "某某大学 · 计算机科学与技术",
        "本科在读（大二）",
        "GPA 3.6 / 4.0"
    ],
    "skills": [
        "HTML / CSS 基础",
        "正在学习 JavaScript",
        "会使用 Git 进行版本管理"
    ],
    "contact": [
        "邮箱：zhang@example.com",
        "微信：zhang_student",
        "GitHub：github.com/zhang"
    ]
}


# ===== 辅助函数 =====
def load_data():
    """从 data.json 读取数据，如果文件不存在则返回默认值"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return DEFAULT_DATA.copy()


def save_data(data):
    """将数据保存到 data.json"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


# ===== API 接口 =====

@app.route('/')
def index():
    """前台首页"""
    return send_file(os.path.join(BASE_DIR, 'index.html'))


@app.route('/admin')
def admin():
    """后台管理页"""
    return send_file(os.path.join(BASE_DIR, 'admin.html'))


@app.route('/api/login', methods=['POST'])
def login():
    """登录验证接口"""
    body = request.get_json()
    username = body.get('username', '')
    password = body.get('password', '')

    if username == ADMIN_USER and password == ADMIN_PASS:
        return jsonify({'ok': True, 'message': '登录成功'})
    else:
        return jsonify({'ok': False, 'message': '用户名或密码错误'})


@app.route('/api/data', methods=['GET'])
def get_data():
    """获取当前文字内容"""
    return jsonify(load_data())


@app.route('/api/data', methods=['POST'])
def update_data():
    """保存修改后的文字内容"""
    data = request.get_json()
    save_data(data)
    return jsonify({'ok': True, 'message': '保存成功'})


@app.route('/api/upload', methods=['POST'])
def upload_avatar():
    """上传个人照片"""
    if 'avatar' not in request.files:
        return jsonify({'ok': False, 'message': '没有收到文件'})

    file = request.files['avatar']
    if file.filename == '':
        return jsonify({'ok': False, 'message': '文件名为空'})

    # 生成唯一文件名，避免重名覆盖
    ext = os.path.splitext(file.filename)[1]  # 获取文件后缀
    filename = 'avatar_' + uuid.uuid4().hex[:8] + ext
    filepath = os.path.join(UPLOAD_DIR, filename)
    file.save(filepath)

    return jsonify({
        'ok': True,
        'filename': filename,
        'url': '/uploads/' + filename
    })


@app.route('/uploads/<path:filename>')
def serve_upload(filename):
    """提供上传的图片访问"""
    return send_from_directory(UPLOAD_DIR, filename)


# ===== 启动服务器 =====
if __name__ == '__main__':
    print('=' * 50)
    print('🚀 服务器启动中...')
    print('📌 前台页面: http://localhost:8080/')
    print('🔐 后台管理: http://localhost:8080/admin')
    print('👤 默认账号: admin')
    print('🔑 默认密码: 123456')
    print('=' * 50)
    app.run(host='0.0.0.0', port=8080, debug=True)
