#!/usr/bin/env python3
from flask import Flask, jsonify, request, abort
from flask_cors import CORS
from config import Config
import secrets
from routes import upload_bp, dashboard_bp, download_bp, lure_bp

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
app.config['TEMPLATES_AUTO_RELOAD'] = True
CORS(app)

app.register_blueprint(upload_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(download_bp)
app.register_blueprint(lure_bp)

@app.route('/status')
def status():
    if request.remote_addr not in ['127.0.0.1', '::1']:
        abort(404)

    return jsonify({'status': 'running'})

if __name__ == '__main__':
    Config.ensure_directories()
    print(f"\n[+] Server: http://{Config.HOST}:{Config.PORT}")
    print(f"[+] Dashboard: http://{Config.HOST}:{Config.PORT}/dashboard")
    print("[+] Expose: ngrok http 5000\n")
    app.run(host=Config.HOST, port=Config.PORT, debug=True, threaded=True)