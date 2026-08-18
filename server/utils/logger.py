from datetime import datetime
from config import Config

class Logger:
    @staticmethod
    def log(message):
        try:
            with open(Config.LOG_FILE, 'a') as f:
                f.write(f"{datetime.utcnow().isoformat()} | {message}\n")
        except Exception:
            pass