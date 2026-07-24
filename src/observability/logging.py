import json
import logging
import os
from datetime import datetime


class JsonLogger:

    def __init__(self):

        os.makedirs("logs", exist_ok=True)

        self.logger = logging.getLogger("delta_chat")

        if not self.logger.handlers:

            self.logger.setLevel(logging.INFO)

            handler = logging.FileHandler("logs/app.log")

            handler.setFormatter(logging.Formatter("%(message)s"))

            self.logger.addHandler(handler)

    def log(self, stage, message):

        data = {
            "timestamp": datetime.now().isoformat(),
            "stage": stage,
            "message": message
        }

        self.logger.info(json.dumps(data))