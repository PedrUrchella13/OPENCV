from __future__ import annotations

from pathlib import Path

from utils.logger import setup_logger


def test_setup_logger_writes_to_file(tmp_path: Path) -> None:
    log_file = tmp_path / "app.log"
    logger = setup_logger("test_logger", level="INFO", log_file=log_file, max_bytes=1024, backup_count=1)

    logger.info("hello from logger")

    assert log_file.exists()
    content = log_file.read_text(encoding="utf-8")
    assert "hello from logger" in content
