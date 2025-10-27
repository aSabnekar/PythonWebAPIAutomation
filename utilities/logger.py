import logging, sys
from datetime import datetime
from pathlib import Path

class Logger:
    """Simple logger wrapper that writes logs to logs/ directory and stdout.""" 
    def __init__(self, name='PythonWebAPIAutomation'):
        self.name = name
        logs_dir = Path('logs')
        logs_dir.mkdir(exist_ok=True)
        self.logfile = logs_dir / f"{self.name}_{datetime.now().strftime('%Y%m%d')}.log"
        self._logger = None

    def get_logger(self):
        """Return a configured logger instance.""" 
        if self._logger:
            return self._logger
        logger = logging.getLogger(self.name)
        logger.setLevel(logging.INFO)
        if not logger.handlers:
            fh = logging.FileHandler(self.logfile, encoding='utf-8')
            sh = logging.StreamHandler(sys.stdout)
            formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(name)s - %(message)s')
            fh.setFormatter(formatter)
            sh.setFormatter(formatter)
            logger.addHandler(fh)
            logger.addHandler(sh)
        self._logger = logger
        return logger
