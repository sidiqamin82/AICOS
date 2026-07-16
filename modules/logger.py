from loguru import logger
import sys
from pathlib import Path

Path("logs").mkdir(exist_ok=True)

logger.remove()
logger.add(sys.stdout, level="INFO")
logger.add("logs/project.log", rotation="5 MB")
