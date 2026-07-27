from __future__ import annotations

from config import ApplicationConfig, ensure_directories, load_config


def test_load_config() -> None:
    config = load_config()
    assert isinstance(config, ApplicationConfig)


def test_ensure_directories_creates_paths(tmp_path) -> None:
    config = ApplicationConfig(output_dir=tmp_path / "outputs", model_dir=tmp_path / "models")
    ensure_directories(config)
    assert (tmp_path / "outputs").exists()
    assert (tmp_path / "outputs" / "images").exists()
