from flask import Flask, request, jsonify, session
from flask_cors import CORS
from flask_session import Session
import os
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'windows-desktop-secret-key-2024'
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_FILE_DIR'] = os.path.join(os.path.dirname(__file__), 'sessions')

os.makedirs(app.config['SESSION_FILE_DIR'], exist_ok=True)
os.makedirs(os.path.join(os.path.dirname(__file__), 'data'), exist_ok=True)

Session(app)
CORS(app, supports_credentials=True)

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

USERS = {
    'admin': {'password': '123456', 'role': 'admin'},
    'user': {'password': 'user123', 'role': 'user'}
}

def get_user_data_path(username):
    return os.path.join(DATA_DIR, f'{username}.json')

def load_user_data(username):
    path = get_user_data_path(username)
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {'icons': [], 'files': {}}

def save_user_data(username, data):
    path = get_user_data_path(username)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({'success': False, 'message': '用户名和密码不能为空'}), 400
    
    if username in USERS and USERS[username]['password'] == password:
        session['username'] = username
        return jsonify({
            'success': True, 
            'user': {'username': username, 'role': USERS[username]['role']}
        })
    
    return jsonify({'success': False, 'message': '用户名或密码错误'}), 401

@app.route('/api/auth/logout', methods=['POST'])
def logout():
    session.pop('username', None)
    return jsonify({'success': True})

@app.route('/api/auth/status', methods=['GET'])
def auth_status():
    if 'username' in session:
        return jsonify({
            'logged_in': True,
            'user': {'username': session['username']}
        })
    return jsonify({'logged_in': False})

@app.route('/api/desktop/save', methods=['POST'])
def save_desktop():
    if 'username' not in session:
        return jsonify({'success': False, 'message': '未登录'}), 401
    
    data = request.get_json()
    username = session['username']
    
    user_data = load_user_data(username)
    user_data['icons'] = data.get('icons', [])
    save_user_data(username, user_data)
    
    return jsonify({'success': True})

@app.route('/api/desktop/state/<username>', methods=['GET'])
def get_desktop_state(username):
    if 'username' not in session:
        return jsonify({'success': False, 'message': '未登录'}), 401
    
    if session['username'] != username:
        return jsonify({'success': False, 'message': '无权访问'}), 403
    
    user_data = load_user_data(username)
    return jsonify({'success': True, 'icons': user_data.get('icons', [])})

@app.route('/api/files/save', methods=['POST'])
def save_file():
    if 'username' not in session:
        return jsonify({'success': False, 'message': '未登录'}), 401
    
    data = request.get_json()
    username = session['username']
    
    user_data = load_user_data(username)
    file_id = data.get('id') or f'file_{datetime.now().timestamp()}'
    
    user_data['files'] = user_data.get('files', {})
    user_data['files'][file_id] = {
        'id': file_id,
        'name': data.get('name', '未命名.txt'),
        'content': data.get('content', ''),
        'type': data.get('type', 'txt'),
        'updated_at': datetime.now().isoformat()
    }
    
    save_user_data(username, user_data)
    
    return jsonify({'success': True, 'file_id': file_id})

@app.route('/api/files/<file_id>', methods=['GET'])
def get_file(file_id):
    if 'username' not in session:
        return jsonify({'success': False, 'message': '未登录'}), 401
    
    username = session['username']
    user_data = load_user_data(username)
    files = user_data.get('files', {})
    
    if file_id in files:
        return jsonify({'success': True, 'file': files[file_id]})
    
    return jsonify({'success': False, 'message': '文件不存在'}), 404

@app.route('/api/files/list', methods=['GET'])
def list_files():
    if 'username' not in session:
        return jsonify({'success': False, 'message': '未登录'}), 401
    
    username = session['username']
    user_data = load_user_data(username)
    files = user_data.get('files', {})
    
    return jsonify({'success': True, 'files': list(files.values())})

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
