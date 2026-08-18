from flask import Blueprint, render_template, jsonify, request, abort
import os
import json
from config import Config

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
def dashboard():
    if request.remote_addr not in ['127.0.0.1', '::1']:
        abort(404)

    rows = []
    stats = {'total': 0, 'images': 0, 'audio': 0, 'pdfs': 0}

    try:
        files = os.listdir(Config.CAPTURE_FOLDER)
        files.sort(reverse=True)

        for fname in files[:200]:
            if fname.endswith('_meta.json'):
                with open(os.path.join(Config.CAPTURE_FOLDER, fname), 'r') as f:
                    data = json.load(f)
                    rows.append((
                        data.get('session_id', ''),
                        data.get('lure_type', ''),
                        data.get('timestamp', ''),
                        data.get('latitude'),
                        data.get('longitude'),
                        data.get('image_path'),
                        data.get('audio_path')
                    ))
            elif fname.endswith('.pdf'):
                rows.append(('pdf', 'pdfconverter', fname, None, None, None, fname))

        stats['total'] = len(files)
        stats['images'] = len([f for f in files if f.endswith('_cam.jpg')])
        stats['audio'] = len([f for f in files if f.endswith('_mic.webm')])
        stats['pdfs'] = len([f for f in files if f.endswith('.pdf')])

    except Exception as e:
        print(f"[!] Dashboard error: {e}")

    return render_template('dashboard.html', rows=rows, stats=stats)

@dashboard_bp.route('/api/markers')
def api_markers():
    if request.remote_addr not in ['127.0.0.1', '::1']:
        abort(404)

    markers = []
    try:
        files = os.listdir(Config.CAPTURE_FOLDER)
        for fname in files:
            if fname.endswith('_meta.json'):
                with open(os.path.join(Config.CAPTURE_FOLDER, fname), 'r') as f:
                    data = json.load(f)
                    lat = data.get('latitude')
                    lon = data.get('longitude')
                    if lat is not None and lon is not None:
                        markers.append({
                            'lat': float(lat),
                            'lon': float(lon),
                            'label': data.get('session_id', 'unknown')[:12]
                        })
    except Exception as e:
        print(f"[!] Markers error: {e}")

    return jsonify(markers)