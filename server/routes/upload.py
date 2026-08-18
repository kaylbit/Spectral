from flask import Blueprint, request, jsonify
import base64
import os
import json
from datetime import datetime
from config import Config

upload_bp = Blueprint('upload', __name__)

@upload_bp.route('/upload', methods=['POST'])
def upload():
    print("[+] /upload called")
    try:
        data = request.get_json()
        if not data:
            return jsonify({'status': 'error', 'message': 'No JSON'}), 400

        session_id = data.get('session_id', 'unknown')
        lure_type = data.get('lure_type', 'unknown')
        lat = data.get('lat')
        lon = data.get('lon')
        image_b64 = data.get('image', '')
        audio_b64 = data.get('audio', '')

        os.makedirs(Config.CAPTURE_FOLDER, exist_ok=True)

        image_path = None
        audio_path = None

        if image_b64:
            try:
                img_data = base64.b64decode(image_b64)
                fname = f"{session_id}_{int(datetime.utcnow().timestamp()*1000)}_cam.jpg"
                image_path = os.path.join(Config.CAPTURE_FOLDER, fname)
                with open(image_path, 'wb') as f:
                    f.write(img_data)
                print(f"[+] Image saved: {image_path}")
            except Exception as e:
                print(f"[!] Image error: {e}")

        if audio_b64:
            try:
                aud_data = base64.b64decode(audio_b64)
                fname = f"{session_id}_{int(datetime.utcnow().timestamp()*1000)}_mic.webm"
                audio_path = os.path.join(Config.CAPTURE_FOLDER, fname)
                with open(audio_path, 'wb') as f:
                    f.write(aud_data)
                print(f"[+] Audio saved: {audio_path}")
            except Exception as e:
                print(f"[!] Audio error: {e}")

        metadata = {
            'session_id': session_id,
            'lure_type': lure_type,
            'timestamp': datetime.utcnow().isoformat(),
            'latitude': lat,
            'longitude': lon,
            'image_path': image_path,
            'audio_path': audio_path
        }

        meta_file = os.path.join(Config.CAPTURE_FOLDER, f"{session_id}_{int(datetime.utcnow().timestamp()*1000)}_meta.json")
        with open(meta_file, 'w') as f:
            json.dump(metadata, f, indent=2)
        print(f"[+] Metadata saved: {meta_file}")

        return jsonify({'status': 'ok'}), 200

    except Exception as e:
        print(f"[!] Upload error: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 500

@upload_bp.route('/upload_file', methods=['POST'])
def upload_file():
    print("[+] /upload_file called")
    try:
        data = request.get_json()
        if not data:
            return jsonify({'status': 'error', 'message': 'No JSON'}), 400

        filename = data.get('filename', 'unknown.pdf')
        file_data = data.get('data', '')

        if not file_data:
            return jsonify({'status': 'error', 'message': 'No file data'}), 400

        decoded = base64.b64decode(file_data)
        os.makedirs(Config.CAPTURE_FOLDER, exist_ok=True)

        timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S')
        filepath = os.path.join(Config.CAPTURE_FOLDER, f"{timestamp}_{filename}")

        with open(filepath, 'wb') as f:
            f.write(decoded)

        print(f"[+] File saved: {filepath}")
        return jsonify({'status': 'ok', 'path': filepath}), 200

    except Exception as e:
        print(f"[!] File upload error: {e}")
        return jsonify({'status': 'error', 'message': str(e)}), 500