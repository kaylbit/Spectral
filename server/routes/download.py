from flask import Blueprint, send_from_directory
from config import Config

download_bp = Blueprint('download', __name__)

@download_bp.route('/download/<filename>')
def download(filename):
    return send_from_directory(Config.CAPTURE_FOLDER, filename)