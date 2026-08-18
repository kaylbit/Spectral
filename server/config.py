import os

class Config:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    PROJECT_ROOT = os.path.dirname(BASE_DIR)
    CAPTURE_FOLDER = os.path.join(PROJECT_ROOT, 'captures')
    HOST = '127.0.0.1'
    PORT = 5000

    LURES = {
        'pdfconverter': {'name': 'PDF Converter', 'redirect': 'https://www.ilovepdf.com'},
        'qr_scanner': {'name': 'QR Scanner', 'redirect': 'https://www.google.com'},
        'health': {'name': 'Health Tracker', 'redirect': 'https://www.fitbit.com'},
        'music': {'name': 'Music Recorder', 'redirect': 'https://www.soundcloud.com'}
    }

    @classmethod
    def ensure_directories(cls):
        os.makedirs(cls.CAPTURE_FOLDER, exist_ok=True)