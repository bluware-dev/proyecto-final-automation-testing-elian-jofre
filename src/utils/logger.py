import logging
import logging.handlers
from pathlib import Path

from src.config import DIR_REPORTES

LOG_FORMAT = (
	"\n[%(asctime)s][%(name)s][%(levelname)s] %(message)s (%(filename)s:%(lineno)d)"
)


class ColorFormatter(logging.Formatter):
	"""Formatter con colores ANSI para la consola."""

	grey = "\x1b[38;20m"
	yellow = "\x1b[33;20m"
	red = "\x1b[31;20m"
	bold_red = "\x1b[31;1m"
	reset = "\x1b[0m"

	FORMATS = {
		logging.DEBUG: grey + LOG_FORMAT + reset,
		logging.INFO: grey + LOG_FORMAT + reset,
		logging.WARNING: yellow + LOG_FORMAT + reset,
		logging.ERROR: red + LOG_FORMAT + reset,
		logging.CRITICAL: bold_red + LOG_FORMAT + reset,
	}

	def format(self, record):
		formatter = logging.Formatter(self.FORMATS.get(record.levelno))
		return formatter.format(record)


class PlainFormatter(logging.Formatter):
	"""Formatter sin colores para el archivo de logging."""

	def __init__(self):
		super().__init__(LOG_FORMAT)


class Logger:
	"""Logger configurable con salida a archivo y consola."""

	def __init__(
		self,
		logger_name: str,
		log_file: Path = DIR_REPORTES / "test.log",
		stream: bool = True,
		level: int = logging.INFO,
	) -> None:
		self._logger = logging.getLogger(logger_name)

		if self._logger.handlers:
			return

		log_file.parent.mkdir(parents=True, exist_ok=True)

		self._logger.setLevel(level)
		self._logger.propagate = False

		file_handler = logging.handlers.RotatingFileHandler(
			filename=log_file,
			encoding="utf-8",
			maxBytes=32 * 1024 * 1024,
			backupCount=5,
		)
		file_handler.setFormatter(PlainFormatter())
		self._logger.addHandler(file_handler)

		if stream:
			console_handler = logging.StreamHandler()
			console_handler.setFormatter(ColorFormatter())
			self._logger.addHandler(console_handler)

	def get(self) -> logging.Logger:
		return self._logger


logger = Logger("automation_testing").get()
