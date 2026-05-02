from flask import Flask, request, jsonify, session, send_from_directory
from flask_cors import CORS
from flask_session import Session
import os
import json
import uuid
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = 'windows-desktop-secret-key-2024'
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_FILE_DIR'] = os.path.join(os.path.dirname(__file__), 'sessions')
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024

os.makedirs(app.config['SESSION_FILE_DIR'], exist_ok=True)
os.makedirs(os.path.join(os.path.dirname(__file__), 'data'), exist_ok=True)
os.makedirs(os.path.join(os.path.dirname(__file__), 'uploads'), exist_ok=True)
os.makedirs(os.path.join(os.path.dirname(__file__), 'wallpapers'), exist_ok=True)

Session(app)
CORS(app, supports_credentials=True)

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
UPLOAD_DIR = os.path.join(os.path.dirname(__file__), 'uploads')
WALLPAPER_DIR = os.path.join(os.path.dirname(__file__), 'wallpapers')

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'bmp', 'webp', 'svg',
                       'mp4', 'avi', 'mov', 'wmv', 'mkv', 'webm', 'flv'}

USERS = {
    'admin': {'password': '123456', 'role': 'admin'},
    'user': {'password': 'user123', 'role': 'user'}
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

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
        use_local = request.args.get('use_local', 'false').lower() == 'true'
        if use_local:
            user_data = load_user_data(username)
            return jsonify({'success': True, 'icons': user_data.get('icons', [])})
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

@app.route('/api/files/upload', methods=['POST'])
def upload_file():
    if 'username' not in session:
        return jsonify({'success': False, 'message': '未登录'}), 401
    
    if 'file' not in request.files:
        return jsonify({'success': False, 'message': '没有文件'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'success': False, 'message': '没有选择文件'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'success': False, 'message': '不支持的文件类型'}), 400
    
    username = session['username']
    user_upload_dir = os.path.join(UPLOAD_DIR, username)
    os.makedirs(user_upload_dir, exist_ok=True)
    
    original_filename = secure_filename(file.filename)
    unique_filename = f"{uuid.uuid4()}_{original_filename}"
    filepath = os.path.join(user_upload_dir, unique_filename)
    
    file.save(filepath)
    
    file_url = f'/api/uploads/{username}/{unique_filename}'
    
    return jsonify({
        'success': True,
        'fileUrl': file_url,
        'filename': original_filename,
        'size': os.path.getsize(filepath)
    })

@app.route('/api/uploads/<username>/<filename>', methods=['GET'])
def serve_uploaded_file(username, filename):
    user_upload_dir = os.path.join(UPLOAD_DIR, username)
    return send_from_directory(user_upload_dir, filename)

@app.route('/api/wallpaper/save', methods=['POST'])
def save_wallpaper():
    if 'username' not in session:
        return jsonify({'success': False, 'message': '未登录'}), 401
    
    data = request.get_json()
    username = session['username']
    wallpaper = data.get('wallpaper', '')
    
    user_data = load_user_data(username)
    user_data['wallpaper'] = wallpaper
    save_user_data(username, user_data)
    
    return jsonify({'success': True})

@app.route('/api/wallpaper/<username>', methods=['GET'])
def get_wallpaper(username):
    if 'username' not in session:
        return jsonify({'success': False, 'message': '未登录'}), 401
    
    if session['username'] != username:
        return jsonify({'success': False, 'message': '无权访问'}), 403
    
    user_data = load_user_data(username)
    wallpaper = user_data.get('wallpaper', None)
    
    return jsonify({'success': True, 'wallpaper': wallpaper})

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
