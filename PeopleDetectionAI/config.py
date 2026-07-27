from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class ApplicationConfig:
    """Configurações compartilhadas do projeto."""

    project_name: str = "PeopleDetectionAI"
    debug: bool = True
    camera_source: str | int = 0
    camera_backend: str = "opencv"
    frame_width: int = 640
    frame_height: int = 480
    show_window: bool = True
    ui_theme: str = "dark"
    ui_window_width: int = 900
    ui_window_height: int = 700
    detector_type: str = "people"
    detector_confidence: float = 0.5
    detector_model_path: str | None = None
    detector_face_model_path: str | None = None
    tracker_type: str = "centroid"
    tracker_max_disappeared: int = 10
    tracker_max_distance: int = 80
    counter_line_position: int = 240
    counter_direction: str = "down"
    facial_detection_enabled: bool = False
    log_level: str = "INFO"
    log_file_path: Path = Path("outputs/logs/people_detection_ai.log")
    log_max_bytes: int = 5_000_000
    log_backup_count: int = 3
    model_dir: Path = Path("models")
    output_dir: Path = Path("outputs")
    window_name: str = "PeopleDetectionAI"


def _resolve_path(raw_value: str | Path | None, fallback: Path) -> Path:
    if raw_value is None:
        return PROJECT_ROOT / fallback

    candidate = Path(raw_value)
    if candidate.is_absolute():
        return candidate
    return PROJECT_ROOT / candidate


def load_config() -> ApplicationConfig:
    """Carrega a configuração a partir de variáveis de ambiente."""

    debug = os.getenv("PEOPLE_DETECTION_DEBUG", "true").lower() in {"1", "true", "yes"}
    camera_source = os.getenv("PEOPLE_DETECTION_CAMERA_SOURCE", "0")
    camera_backend = os.getenv("PEOPLE_DETECTION_CAMERA_BACKEND", "opencv")
    frame_width = int(os.getenv("PEOPLE_DETECTION_FRAME_WIDTH", "640"))
    frame_height = int(os.getenv("PEOPLE_DETECTION_FRAME_HEIGHT", "480"))
    show_window = os.getenv("PEOPLE_DETECTION_SHOW_WINDOW", "true").lower() in {"1", "true", "yes"}
    ui_theme = os.getenv("PEOPLE_DETECTION_UI_THEME", "dark")
    ui_window_width = int(os.getenv("PEOPLE_DETECTION_UI_WINDOW_WIDTH", "900"))
    ui_window_height = int(os.getenv("PEOPLE_DETECTION_UI_WINDOW_HEIGHT", "700"))
    detector_type = os.getenv("PEOPLE_DETECTION_DETECTOR_TYPE", "people")
    detector_confidence = float(os.getenv("PEOPLE_DETECTION_DETECTOR_CONFIDENCE", "0.5"))
    detector_model_path = os.getenv("PEOPLE_DETECTION_DETECTOR_MODEL_PATH")
    detector_face_model_path = os.getenv("PEOPLE_DETECTION_FACE_MODEL_PATH")
    tracker_type = os.getenv("PEOPLE_DETECTION_TRACKER_TYPE", "centroid")
    tracker_max_disappeared = int(os.getenv("PEOPLE_DETECTION_TRACKER_MAX_DISAPPEARED", "10"))
    tracker_max_distance = int(os.getenv("PEOPLE_DETECTION_TRACKER_MAX_DISTANCE", "80"))
    counter_line_position = int(os.getenv("PEOPLE_DETECTION_COUNTER_LINE_POSITION", "240"))
    counter_direction = os.getenv("PEOPLE_DETECTION_COUNTER_DIRECTION", "down")
    facial_detection_enabled = os.getenv("PEOPLE_DETECTION_FACIAL_DETECTION_ENABLED", "false").lower() in {"1", "true", "yes"}
    log_level = os.getenv("PEOPLE_DETECTION_LOG_LEVEL", "INFO")
    log_file_path = _resolve_path(os.getenv("PEOPLE_DETECTION_LOG_FILE_PATH"), Path("outputs/logs/people_detection_ai.log"))
    log_max_bytes = int(os.getenv("PEOPLE_DETECTION_LOG_MAX_BYTES", "5000000"))
    log_backup_count = int(os.getenv("PEOPLE_DETECTION_LOG_BACKUP_COUNT", "3"))
    model_dir = _resolve_path(os.getenv("PEOPLE_DETECTION_MODEL_DIR"), Path("models"))
    output_dir = _resolve_path(os.getenv("PEOPLE_DETECTION_OUTPUT_DIR"), Path("outputs"))

    return ApplicationConfig(
        debug=debug,
        camera_source=camera_source,
        camera_backend=camera_backend,
        frame_width=frame_width,
        frame_height=frame_height,
        show_window=show_window,
        ui_theme=ui_theme,
        ui_window_width=ui_window_width,
        ui_window_height=ui_window_height,
        detector_type=detector_type,
        detector_confidence=detector_confidence,
        detector_model_path=detector_model_path,
        detector_face_model_path=detector_face_model_path,
        tracker_type=tracker_type,
        tracker_max_disappeared=tracker_max_disappeared,
        tracker_max_distance=tracker_max_distance,
        counter_line_position=counter_line_position,
        counter_direction=counter_direction,
        facial_detection_enabled=facial_detection_enabled,
        log_level=log_level,
        log_file_path=log_file_path,
        log_max_bytes=log_max_bytes,
        log_backup_count=log_backup_count,
        model_dir=model_dir,
        output_dir=output_dir,
    )


def ensure_directories(config: ApplicationConfig) -> None:
    """Cria os diretórios principais do projeto se ainda não existirem."""

    for directory in (config.model_dir, config.output_dir, config.output_dir / "images", config.output_dir / "videos"):
        directory.mkdir(parents=True, exist_ok=True)

    config.log_file_path.parent.mkdir(parents=True, exist_ok=True)


def to_dict(config: ApplicationConfig) -> dict[str, Any]:
    """Converte o objeto de configuração em um dicionário simples."""

    return {
        "project_name": config.project_name,
        "debug": config.debug,
        "camera_source": config.camera_source,
        "camera_backend": config.camera_backend,
        "frame_width": config.frame_width,
        "frame_height": config.frame_height,
        "show_window": config.show_window,
        "ui_theme": config.ui_theme,
        "ui_window_width": config.ui_window_width,
        "ui_window_height": config.ui_window_height,
        "detector_type": config.detector_type,
        "detector_confidence": config.detector_confidence,
        "detector_model_path": config.detector_model_path,
        "detector_face_model_path": config.detector_face_model_path,
        "tracker_type": config.tracker_type,
        "tracker_max_disappeared": config.tracker_max_disappeared,
        "tracker_max_distance": config.tracker_max_distance,
        "counter_line_position": config.counter_line_position,
        "counter_direction": config.counter_direction,
        "facial_detection_enabled": config.facial_detection_enabled,
        "log_level": config.log_level,
        "log_file_path": str(config.log_file_path),
        "log_max_bytes": config.log_max_bytes,
        "log_backup_count": config.log_backup_count,
        "model_dir": str(config.model_dir),
        "output_dir": str(config.output_dir),
        "window_name": config.window_name,
    }
