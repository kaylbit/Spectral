from models import CaptureModel

class CaptureService:
    def __init__(self):
        self.model = CaptureModel()

    def process_capture(self, session_id, lure_type, data):
        return {'status': 'ok'}

    def get_dashboard_data(self, limit=200):
        rows = self.model.get_all(limit)
        stats = self.model.get_stats()
        return {'rows': rows, 'stats': stats}