# -*- coding: utf-8 -*-
"""
睦康AI应用场景征集与投票
Flask + SQLite，单文件部署到 Render.com
"""
import sqlite3
import os
import uuid
import time
from flask import Flask, render_template, request, jsonify, g

DATABASE = os.path.join(os.path.dirname(__file__), 'votes.db')
app = Flask(__name__)
app.config['DATABASE'] = DATABASE

# ── 数据库初始化 ──────────────────────────────────────────
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(exception):
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db():
    db = get_db()
    db.executescript('''
        CREATE TABLE IF NOT EXISTS ideas (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT    NOT NULL,
            description TEXT    DEFAULT '',
            created_at  REAL    NOT NULL,
            created_by  TEXT    DEFAULT '匿名'
        );

        CREATE TABLE IF NOT EXISTS votes (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            idea_id     INTEGER NOT NULL,
            voter_id    TEXT    NOT NULL,
            created_at  REAL    NOT NULL,
            UNIQUE(idea_id, voter_id)
        );

        CREATE TABLE IF NOT EXISTS voters (
            voter_id    TEXT PRIMARY KEY,
            nickname    TEXT,
            created_at  REAL
        );
    ''')
    # 预置几个初始场景
    cur = db.execute('SELECT COUNT(*) FROM ideas')
    if cur.fetchone()[0] == 0:
        initial_ideas = [
            ('AI开发医疗表单（医美/康复科等）', '用AI自动生成和打印各类医疗表单，减少重复排版工作'),
            ('AI建立表结构知识库', '将CRM、HR、财务等系统的表结构文档化，方便查询和新人上手'),
            ('AI自动写周报', '根据项目进度自动生成周报初稿，减少手工汇报时间'),
            ('AI分析CRM回款数据', '自动追踪合同回款节点，生成逾期预警和完成率报告'),
            ('AI生成项目建议书/投标文档', '根据项目背景自动生成建议书框架和投标技术方案'),
            ('AI整理会议纪要', '转录+提炼会议要点，自动生成待办事项列表'),
        ]
        t = time.time()
        db.executemany(
            'INSERT INTO ideas (title,description,created_at) VALUES (?,?,?)',
            [(t, d, t) for t, d in initial_ideas]
        )
        db.commit()

# ── 路由 ─────────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/ideas', methods=['GET'])
def get_ideas():
    db = get_db()
    ideas = db.execute('''
        SELECT i.id, i.title, i.description, i.created_at, i.created_by,
               COUNT(v.id) AS vote_count
        FROM ideas i
        LEFT JOIN votes v ON i.id = v.idea_id
        GROUP BY i.id
        ORDER BY vote_count DESC, i.created_at DESC
    ''').fetchall()
    return jsonify([dict(r) for r in ideas])

@app.route('/api/ideas', methods=['POST'])
def add_idea():
    data = request.get_json()
    title = (data.get('title') or '').strip()
    description = (data.get('description') or '').strip()
    voter_id = data.get('voter_id') or ''
    nickname = (data.get('nickname') or '匿名').strip()

    if not title:
        return jsonify({'error': '场景名称不能为空'}), 400
    if len(title) > 100:
        return jsonify({'error': '名称不能超过100字'}), 400

    db = get_db()
    idea_id = db.execute(
        'INSERT INTO ideas (title,description,created_at,created_by) VALUES (?,?,?,?)',
        (title, description, time.time(), nickname)
    ).lastrowid
    db.commit()
    return jsonify({'id': idea_id, 'title': title, 'description': description,
                     'vote_count': 0, 'created_by': nickname})

@app.route('/api/vote', methods=['POST'])
def vote():
    data = request.get_json()
    idea_id = data.get('idea_id')
    voter_id = data.get('voter_id') or ''

    if not voter_id:
        voter_id = str(uuid.uuid4())

    db = get_db()
    try:
        db.execute(
            'INSERT INTO votes (idea_id, voter_id, created_at) VALUES (?,?,?)',
            (idea_id, voter_id, time.time())
        )
        db.commit()
    except sqlite3.IntegrityError:
        return jsonify({'error': '您已经投过票了', 'voter_id': voter_id}), 409

    vote_count = db.execute(
        'SELECT COUNT(*) FROM votes WHERE idea_id = ?', (idea_id,)
    ).fetchone()[0]
    return jsonify({'voter_id': voter_id, 'vote_count': vote_count})

@app.route('/api/my-votes/<voter_id>', methods=['GET'])
def my_votes(voter_id):
    db = get_db()
    rows = db.execute(
        'SELECT idea_id FROM votes WHERE voter_id = ?', (voter_id,)
    ).fetchall()
    return jsonify([r['idea_id'] for r in rows])

if __name__ == '__main__':
    init_db()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
