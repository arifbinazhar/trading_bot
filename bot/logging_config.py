
import logging
import json
import os

def setup_logging(log_file='trading_bot.log', level=logging.INFO):
    """Configures structured logging for the application."""

    # Ensure the logs directory exists
    log_dir = 'logs'
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    log_filepath = os.path.join(log_dir, log_file)

    logger = logging.getLogger('trading_bot')
    logger.setLevel(level)

    # Prevent adding multiple handlers if setup_logging is called multiple times
    if not logger.handlers:
        # File handler for structured logging
        file_handler = logging.FileHandler(log_filepath)
        file_handler.setLevel(level)

        # Custom formatter for structured JSON logs
        class JsonFormatter(logging.Formatter):
            def format(self, record):
                log_record = {
                    "timestamp": self.formatTime(record, self.datefmt),
                    "level": record.levelname,
                    "logger_name": record.name,
                    "message": record.getMessage()
                }
                if record.exc_info:
                    log_record["exception"] = self.formatException(record.exc_info)
                if record.stack_info:
                    log_record["stack_info"] = self.formatStack(record.stack_info)
                return json.dumps(log_record)

        formatter = JsonFormatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        # Optional: Add a stream handler for console output (non-structured)
        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
        logger.addHandler(stream_handler)

    return logger
