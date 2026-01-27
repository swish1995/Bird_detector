"""조류 탐지 결과 표시 위젯"""
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QSizePolicy
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QImage, QPixmap, QPainter, QPen, QColor, QFont
import numpy as np

from ..core.bird_detector import BirdDetector, DetectionResult


class DetectionWidget(QWidget):
    """조류 탐지 결과 시각화 위젯"""

    def __init__(self):
        super().__init__()
        self._bird_detector = BirdDetector()
        self._last_result: DetectionResult = DetectionResult()

        self._init_ui()

    def _init_ui(self):
        """UI 초기화"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)

        # 상단 정보 표시
        info_container = QWidget()
        info_container.setStyleSheet("background-color: #333333; border-radius: 6px;")
        info_container.setFixedHeight(42)
        info_layout = QVBoxLayout(info_container)
        info_layout.setContentsMargins(10, 6, 10, 6)

        self._info_label = QLabel("조류 탐지 대기 중...")
        self._info_label.setStyleSheet("color: #ccc; font-size: 12px; font-weight: bold;")
        info_layout.addWidget(self._info_label)

        layout.addWidget(info_container)

        # 탐지 결과 이미지 표시 영역
        self._detection_label = QLabel()
        self._detection_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._detection_label.setStyleSheet("background-color: #1a1a1a; border-radius: 6px;")
        self._detection_label.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Expanding
        )
        self._detection_label.setMinimumSize(320, 240)
        layout.addWidget(self._detection_label)

        # 하단 상태 표시
        status_container = QWidget()
        status_container.setStyleSheet("background-color: #404040; border-radius: 6px;")
        status_container.setFixedHeight(50)
        status_layout = QVBoxLayout(status_container)
        status_layout.setContentsMargins(10, 5, 10, 5)

        self._status_label = QLabel("FPS: -- | 추론: --ms")
        self._status_label.setStyleSheet("color: #aaa; font-size: 11px;")
        status_layout.addWidget(self._status_label)

        layout.addWidget(status_container)

    def process_frame(self, frame: np.ndarray):
        """프레임 처리 및 조류 탐지"""
        # 탐지 수행
        result = self._bird_detector.detect(frame, filter_bird_only=True)
        self._last_result = result

        # 바운딩 박스 그리기
        output_frame = self._bird_detector.draw_detections(frame, result)

        # 결과 표시
        self._display_frame(output_frame)
        self._update_info(result)

    def _display_frame(self, frame: np.ndarray):
        """프레임 표시"""
        rgb_frame = frame[:, :, ::-1].copy()
        h, w, ch = rgb_frame.shape

        bytes_per_line = ch * w
        q_img = QImage(rgb_frame.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)

        label_size = self._detection_label.size()
        scaled_pixmap = QPixmap.fromImage(q_img).scaled(
            label_size,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        self._detection_label.setPixmap(scaled_pixmap)

    def _update_info(self, result: DetectionResult):
        """정보 업데이트"""
        if result.detected:
            bird_count = result.count
            avg_conf = sum(result.confidences) / len(result.confidences) if result.confidences else 0
            self._info_label.setText(f"조류 탐지됨: {bird_count}마리 (평균 신뢰도: {avg_conf:.1%})")
            self._info_label.setStyleSheet("color: #4a9; font-size: 12px; font-weight: bold;")
        else:
            self._info_label.setText("조류 미탐지")
            self._info_label.setStyleSheet("color: #999; font-size: 12px; font-weight: bold;")

        # 상태 업데이트
        self._status_label.setText(f"추론 시간: {result.inference_time:.1f}ms")

    def clear(self):
        """화면 초기화"""
        self._detection_label.clear()
        self._detection_label.setStyleSheet("background-color: #1a1a1a; border-radius: 6px;")
        self._info_label.setText("조류 탐지 대기 중...")
        self._info_label.setStyleSheet("color: #ccc; font-size: 12px; font-weight: bold;")
        self._status_label.setText("FPS: -- | 추론: --ms")

    def release(self):
        """리소스 해제"""
        self._bird_detector.release()

    @property
    def last_result(self) -> DetectionResult:
        """마지막 탐지 결과"""
        return self._last_result
