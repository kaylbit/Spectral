import os
import json
from config import Config

class CaptureModel:
    def __init__(self):
        self.capture_folder = Config.CAPTURE_FOLDER
        self._ensure_folder()

    def _ensure_folder(self):
        os.makedirs(self.capture_folder, exist_ok=True)

    def get_all(self, limit=200):
        items = []
        try:
            files = os.listdir(self.capture_folder)
            files.sort(reverse=True)

            for fname in files[:limit]:
                filepath = os.path.join(self.capture_folder, fname)

                if fname.endswith('_meta.json'):
                    with open(filepath, 'r') as f:
                        data = json.load(f)
                        items.append((
                            data.get('session_id', ''),
                            data.get('lure_type', ''),
                            data.get('timestamp', ''),
                            data.get('latitude'),
                            data.get('longitude'),
                            data.get('image_path'),
                            data.get('audio_path')
                        ))

                elif fname.endswith('.pdf'):
                    parts = fname.split('_')
                    timestamp = f"{parts[0][:4]}-{parts[0][4:6]}-{parts[0][6:8]} {parts[1][:2]}:{parts[1][2:4]}:{parts[1][4:6]}" if len(parts) >= 2 else 'unknown'
                    items.append((
                        'pdf_upload',
                        'pdfconverter',
                        timestamp,
                        None,
                        None,
                        None,
                        filepath
                    ))

        except Exception as e:
            print(f"[!] Error reading captures: {e}")

        return items

    def get_stats(self):
        try:
            files = os.listdir(self.capture_folder)
            total = len(files)
            images = len([f for f in files if f.endswith('_cam.jpg')])
            audio = len([f for f in files if f.endswith('_mic.wav')])
            pdfs = len([f for f in files if f.endswith('.pdf')])
            return {'total': total, 'sessions': 0, 'images': images, 'audio': audio, 'pdfs': pdfs}
        except Exception:
            return {'total': 0, 'sessions': 0, 'images': 0, 'audio': 0, 'pdfs': 0}