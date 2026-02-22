"""Logging system with colored output and file logging"""

import logging
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional
from colorama import Fore, Style, init

# Initialize colorama for Windows support
init(autoreset=True)


class ColoredFormatter(logging.Formatter):
    """Custom formatter with colored output"""

    COLORS = {
        'DEBUG': Fore.CYAN,
        'INFO': Fore.WHITE,
        'WARNING': Fore.YELLOW,
        'ERROR': Fore.RED,
        'CRITICAL': Fore.RED + Style.BRIGHT,
        'SUCCESS': Fore.GREEN,
    }

    def format(self, record):
        # Add color to level name
        if hasattr(record, 'levelname'):
            levelname = record.levelname
            if levelname in self.COLORS:
                record.levelname = f"{self.COLORS[levelname]}{levelname}{Style.RESET_ALL}"

        return super().format(record)


class Logger:
    """Enhanced logging with colored console output and file logging"""

    # Add SUCCESS level
    SUCCESS_LEVEL = 25
    logging.addLevelName(SUCCESS_LEVEL, 'SUCCESS')

    _instances = {}
    _root_configured = False

    def __init__(self, name: str, config: Optional[dict] = None):
        """
        Initialize logger

        Args:
            name: Logger name
            config: Optional logging configuration
        """
        self.name = name
        self.logger = logging.getLogger(name)

        # Configure root logger only once
        if not Logger._root_configured:
            self._configure_root_logger(config or {})
            Logger._root_configured = True

    def _configure_root_logger(self, config: dict):
        """Configure the root logger"""
        level_str = config.get('level', 'INFO')
        level = getattr(logging, level_str, logging.INFO)

        # Clear existing handlers
        root_logger = logging.getLogger()
        root_logger.handlers.clear()
        root_logger.setLevel(level)

        # Console handler with colors
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(level)

        console_formatter = ColoredFormatter(
            fmt='%(levelname)s [%(name)s] %(message)s',
            datefmt='%H:%M:%S'
        )
        console_handler.setFormatter(console_formatter)
        root_logger.addHandler(console_handler)

        # File handler if enabled
        if config.get('log_to_file', False):
            log_file = config.get('log_file', 'logs/bank_organizer.log')
            self._setup_file_handler(root_logger, log_file, level, config)

    def _setup_file_handler(self, logger, log_file: str, level, config: dict):
        """Setup file logging handler"""
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)

        # Rotate log file if it's too large
        max_size_mb = config.get('max_log_size_mb', 10)
        if log_path.exists():
            size_mb = log_path.stat().st_size / (1024 * 1024)
            if size_mb > max_size_mb:
                # Rename old log
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                backup_path = log_path.parent / f"{log_path.stem}_{timestamp}.log"
                log_path.rename(backup_path)

        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(level)

        file_formatter = logging.Formatter(
            fmt='%(asctime)s %(levelname)s [%(name)s] %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_formatter)
        logger.addHandler(file_handler)

    def debug(self, message: str):
        """Log debug message"""
        self.logger.debug(message)

    def info(self, message: str):
        """Log info message"""
        self.logger.info(message)

    def warning(self, message: str):
        """Log warning message"""
        self.logger.warning(message)

    def error(self, message: str):
        """Log error message"""
        self.logger.error(message)

    def critical(self, message: str):
        """Log critical message"""
        self.logger.critical(message)

    def success(self, message: str):
        """Log success message"""
        self.logger.log(Logger.SUCCESS_LEVEL, message)

    def exception(self, message: str):
        """Log exception with traceback"""
        self.logger.exception(message)

    @staticmethod
    def configure_from_config(config: dict):
        """
        Configure logging from config dictionary

        Args:
            config: Logging configuration
        """
        Logger._root_configured = False
        logger = Logger("root", config)
