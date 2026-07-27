from __future__ import annotations

import cv2

from camera.camera import create_camera
from config import ApplicationConfig, ensure_directories, load_config
from counter.people_counter import PeopleCounter
from detector.detector_factory import build_detector
from services.capture_service import CaptureService
from services.counter_service import CounterService
from services.detection_service import DetectionService
from services.tracking_service import TrackingService
from tracker import build_tracker
from ui.dashboard import Dashboard
from ui.interface import PeopleDetectionUI
from utils.fps import FpsCounter
from utils.logger import setup_logger
from utils.metrics import RuntimeMetrics


def main() -> None:
    """Ponto de entrada principal do projeto com fluxo de captura, detecção, rastreamento e contagem."""

    config: ApplicationConfig = load_config()
    ensure_directories(config)

    logger = setup_logger(
        "people_detection_ai",
        level=config.log_level,
        log_file=config.log_file_path,
        max_bytes=config.log_max_bytes,
        backup_count=config.log_backup_count,
    )
    logger.info("Inicializando o fluxo de captura, detecção, rastreamento e contagem.")
    logger.info("Configuração carregada: %s", config)

    camera = create_camera(
        source=config.camera_source,
        backend=config.camera_backend,
        name="Camera Principal",
        width=config.frame_width,
        height=config.frame_height,
    )

    capture_service = CaptureService(
        camera=camera,
        frame_width=config.frame_width,
        frame_height=config.frame_height,
        logger=logger,
    )
    detector = build_detector(
        detector_type=config.detector_type,
        model_path=config.detector_model_path,
        confidence=config.detector_confidence,
    )
    detection_service = DetectionService(detector=detector)
    tracker = build_tracker(
        tracker_type=config.tracker_type,
        max_disappeared=config.tracker_max_disappeared,
        max_distance=config.tracker_max_distance,
    )
    tracking_service = TrackingService(tracker=tracker)
    counter = PeopleCounter(line_position=config.counter_line_position, direction=config.counter_direction)
    counter_service = CounterService(counter=counter)
    dashboard = Dashboard()
    fps_counter = FpsCounter()
    runtime_metrics = RuntimeMetrics()
    ui = PeopleDetectionUI(window_title=config.window_name, width=config.ui_window_width, height=config.ui_window_height)

    logger.info("Componentes inicializados com sucesso para a execução principal.")

    if not capture_service.start():
        logger.error("Não foi possível iniciar a captura de vídeo.")
        raise SystemExit(1)

    logger.info("Captura iniciada com sucesso. Pressione 'q' para encerrar.")

    while True:
        runtime_metrics.begin_frame()
        success, frame = capture_service.read_frame()
        if not success or frame is None:
            logger.warning("Frame não disponível. Tentando novamente...")
            continue

        detections = detection_service.process_frame(frame)
        tracked_detections = tracking_service.update(detections)
        count = counter_service.update(tracked_detections)
        fps_value = fps_counter.update()

        logger.debug("Frame processado - FPS: %.2f, contagem: %d, detecções: %d", fps_value, count, len(tracked_detections))

        if config.facial_detection_enabled:
            face_detector = build_detector("face", model_path=config.detector_face_model_path, confidence=config.detector_confidence)
            face_detections = face_detector.detect(frame)
            tracked_detections.extend(face_detections)

        runtime_metrics.end_frame(people_count=count, detections_count=len(tracked_detections))

        rendered_frame = dashboard.render(
            frame=frame,
            detections=tracked_detections,
            count=count,
            camera_name=camera.name,
            fps=fps_value,
            metrics_lines=runtime_metrics.summary_lines(camera.name),
        )

        if config.show_window:
            cv2.line(rendered_frame, (0, config.counter_line_position), (frame.shape[1], config.counter_line_position), (255, 0, 0), 2)
            cv2.putText(rendered_frame, f"Linha: {config.counter_line_position}", (10, 135), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
            cv2.imshow(config.window_name, rendered_frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        ui.set_frame(
            rendered_frame,
            status="Executando",
            summary=runtime_metrics.summary_text(camera.name),
        )

    capture_service.stop()
    if config.show_window:
        cv2.destroyAllWindows()
    logger.info("Fluxo encerrado com sucesso.")


if __name__ == "__main__":
    main()
