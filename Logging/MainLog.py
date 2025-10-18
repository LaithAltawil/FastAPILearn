import logging
import sys
from datetime import datetime
from pathlib import Path

try:
    import colorlog
except ImportError:
    colorlog = None
    print("colorlog not installed. Install with: pip install colorlog")


class MLLogger:
    """
    Advanced logging system for ML and Data Science projects.
    Features: colored console output, file logging, timestamps, multiple log levels.
    """

    def __init__(self, name="MLProject", log_dir="logs", log_file=None):
        """
        Initialize the logger.

        Args:
            name: Name of the logger (typically your project name)
            log_dir: Directory to store log files
            log_file: Optional specific log file name (default: timestamp-based)
        """
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        self.logger.handlers = []  # Clear existing handlers

        # Create logs directory
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)

        # Generate log filename with timestamp if not provided
        if log_file is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            log_file = f"{name}_{timestamp}.log"

        self.log_path = self.log_dir / log_file

        # Setup handlers
        self._setup_file_handler()
        self._setup_console_handler()

    def _setup_file_handler(self):
        """Setup file handler with detailed formatting."""
        file_formatter = logging.Formatter(
            fmt='%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        file_handler = logging.FileHandler(self.log_path, mode='a', encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(file_formatter)
        self.logger.addHandler(file_handler)

    def _setup_console_handler(self):
        """Setup console handler with colors if colorlog is available."""
        if colorlog and sys.stderr.isatty():
            # Colored console output
            console_formatter = colorlog.ColoredFormatter(
                fmt='%(log_color)s%(asctime)s | %(levelname)-8s%(reset)s | %(blue)s%(name)s%(reset)s | %(message)s',
                datefmt='%H:%M:%S',
                log_colors={
                    'DEBUG': 'cyan',
                    'INFO': 'green',
                    'WARNING': 'yellow',
                    'ERROR': 'red',
                    'CRITICAL': 'bold_red',
                },
                secondary_log_colors={},
                style='%'
            )
        else:
            # Plain console output
            console_formatter = logging.Formatter(
                fmt='%(asctime)s | %(levelname)-8s | %(name)s | %(message)s',
                datefmt='%H:%M:%S'
            )

        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        console_handler.setFormatter(console_formatter)
        self.logger.addHandler(console_handler)

    # Convenience methods for different log levels
    def debug(self, message, *args, **kwargs):
        """Log debug message (detailed information for diagnosing problems)."""
        self.logger.debug(message, *args, **kwargs)

    def info(self, message, *args, **kwargs):
        """Log info message (general informational messages)."""
        self.logger.info(message, *args, **kwargs)

    def warning(self, message, *args, **kwargs):
        """Log warning message (something unexpected but not critical)."""
        self.logger.warning(message, *args, **kwargs)

    def error(self, message, *args, **kwargs):
        """Log error message (serious problem that needs attention)."""
        self.logger.error(message, *args, **kwargs)

    def critical(self, message, *args, **kwargs):
        """Log critical message (very serious error, program may abort)."""
        self.logger.critical(message, *args, **kwargs)

    def exception(self, message, *args, **kwargs):
        """Log exception with traceback (use in except blocks)."""
        self.logger.exception(message, *args, **kwargs)

    # ML/DS specific convenience methods
    def log_model_info(self, model_name, params):
        """Log model information."""
        self.info(f"Model: {model_name}")
        self.info(f"Parameters: {params}")

    def log_metrics(self, metrics_dict):
        """Log model metrics."""
        metrics_str = " | ".join([f"{k}: {v:.4f}" if isinstance(v, float) else f"{k}: {v}"
                                  for k, v in metrics_dict.items()])
        self.info(f"Metrics: {metrics_str}")

    def log_dataset_info(self, dataset_name, shape, features=None):
        """Log dataset information."""
        self.info(f"Dataset: {dataset_name} | Shape: {shape}")
        if features:
            self.debug(f"Features: {features}")

    def log_experiment_start(self, experiment_name):
        """Log experiment start."""
        self.info("=" * 50)
        self.info(f"EXPERIMENT START: {experiment_name}")
        self.info("=" * 50)

    def log_experiment_end(self, experiment_name):
        """Log experiment end."""
        self.info("=" * 50)
        self.info(f"EXPERIMENT END: {experiment_name}")
        self.info("=" * 50)


