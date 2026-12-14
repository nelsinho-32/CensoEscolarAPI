import logging
from logging.handlers import RotatingFileHandler
from logging import StreamHandler

logger = logging.getLogger(__name__)

logger.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

file_handler = RotatingFileHandler(
    "app.log", maxBytes=100000, backupCount=3)
file_handler.setFormatter(formatter)

console_handler = StreamHandler()
console_handler.setFormatter(formatter)

logger.addHandler(file_handler)
logger.addHandler(console_handler)
