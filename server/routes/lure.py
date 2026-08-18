from flask import Blueprint, render_template, abort, request, abort
from config import Config

lure_bp = Blueprint('lure', __name__)

@lure_bp.route('/')
def index():
    if request.remote_addr not in ['127.0.0.1', '::1']:
        abort(404)

    return render_template('select_lure.html', lures=Config.LURES)

@lure_bp.route('/pdfconverter')
def pdfconverter():
    return render_template('index.html', lure=Config.LURES['pdfconverter'], lure_type='pdfconverter')

@lure_bp.route('/qr_scanner')
def qr_scanner():
    return render_template('index.html', lure=Config.LURES['qr_scanner'], lure_type='qr_scanner')

@lure_bp.route('/health')
def health():
    return render_template('index.html', lure=Config.LURES['health'], lure_type='health')

@lure_bp.route('/music')
def music():
    return render_template('index.html', lure=Config.LURES['music'], lure_type='music')

@lure_bp.route('/<path:invalid>')
def invalid(invalid):
    abort(404)