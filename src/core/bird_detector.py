"""조류 탐지 모듈 - YOLOv8 기반"""
import cv2
import numpy as np
from dataclasses import dataclass, field
from typing import Optional, List
import time


@dataclass
class BoundingBox:
    """바운딩 박스 데이터 클래스"""
    x1: float
    y1: float
    x2: float
    y2: float

    @property
    def width(self) -> float:
        return self.x2 - self.x1

    @property
    def height(self) -> float:
        return self.y2 - self.y1

    @property
    def area(self) -> float:
        return self.width * self.height

    @property
    def center(self) -> tuple:
        return ((self.x1 + self.x2) / 2, (self.y1 + self.y2) / 2)


@dataclass
class DetectionResult:
    """탐지 결과 데이터 클래스"""
    detected: bool = False
    count: int = 0
    boxes: List[BoundingBox] = field(default_factory=list)
    confidences: List[float] = field(default_factory=list)
    class_names: List[str] = field(default_factory=list)
    inference_time: float = 0.0


class BirdDetector:
    """YOLOv8 기반 조류 탐지 클래스"""

    # COCO 데이터셋에서 bird 클래스 ID
    BIRD_CLASS_ID = 14

    def __init__(
        self,
        model_path: str = None,
        confidence: float = 0.25,  # 낮춰서 더 많이 탐지
        device: str = 'auto',
        imgsz: int = 1280,  # 입력 이미지 크기 증가
        max_det: int = 300  # 최대 탐지 개수
    ):
        """
        BirdDetector 초기화

        Args:
            model_path: YOLO 모델 경로 (None이면 기본 yolov8s.pt)
            confidence: 탐지 신뢰도 임계값
            device: 'cpu', 'cuda', 'auto'
            imgsz: 입력 이미지 크기 (클수록 정확, 느림)
            max_det: 최대 탐지 개수
        """
        self._confidence = confidence
        self._device = device
        self._model = None
        self._model_path = model_path or 'yolov8s.pt'  # small 모델로 업그레이드
        self._imgsz = imgsz
        self._max_det = max_det

        self._initialize()

    def _initialize(self):
        """모델 초기화"""
        try:
            from ultralytics import YOLO
            self._model = YOLO(self._model_path)
            print(f"YOLO 모델 로드됨: {self._model_path}")
        except ImportError:
            print("ultralytics 패키지가 설치되지 않았습니다.")
            print("pip install ultralytics 명령으로 설치해주세요.")
            raise
        except Exception as e:
            print(f"모델 로드 실패: {e}")
            raise

    def detect(self, frame: np.ndarray, filter_bird_only: bool = True) -> DetectionResult:
        """
        프레임에서 조류 탐지

        Args:
            frame: BGR 형식의 이미지 (OpenCV)
            filter_bird_only: True면 bird 클래스만 반환

        Returns:
            DetectionResult: 탐지 결과
        """
        if self._model is None:
            return DetectionResult()

        start_time = time.time()

        # YOLO 추론 (향상된 설정)
        results = self._model(
            frame,
            conf=self._confidence,
            iou=0.5,  # NMS IOU 임계값
            imgsz=self._imgsz,  # 입력 이미지 크기
            max_det=self._max_det,  # 최대 탐지 개수
            verbose=False,
            device='cpu' if self._device == 'cpu' else None
        )

        inference_time = (time.time() - start_time) * 1000  # ms

        boxes = []
        confidences = []
        class_names = []

        for r in results:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                xyxy = box.xyxy[0].cpu().numpy()

                # bird 클래스만 필터링 (옵션)
                if filter_bird_only and cls_id != self.BIRD_CLASS_ID:
                    continue

                boxes.append(BoundingBox(
                    x1=float(xyxy[0]),
                    y1=float(xyxy[1]),
                    x2=float(xyxy[2]),
                    y2=float(xyxy[3])
                ))
                confidences.append(conf)

                # 클래스 이름
                cls_name = self._model.names.get(cls_id, f"class_{cls_id}")
                class_names.append(cls_name)

        return DetectionResult(
            detected=len(boxes) > 0,
            count=len(boxes),
            boxes=boxes,
            confidences=confidences,
            class_names=class_names,
            inference_time=inference_time
        )

    def draw_detections(self, frame: np.ndarray, result: DetectionResult) -> np.ndarray:
        """
        탐지 결과를 프레임에 그리기

        Args:
            frame: 원본 프레임
            result: 탐지 결과

        Returns:
            바운딩 박스가 그려진 프레임
        """
        output = frame.copy()

        for i, box in enumerate(result.boxes):
            # 바운딩 박스
            x1, y1, x2, y2 = int(box.x1), int(box.y1), int(box.x2), int(box.y2)
            cv2.rectangle(output, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # 라벨
            conf = result.confidences[i]
            cls_name = result.class_names[i]
            label = f"{cls_name}: {conf:.2f}"

            # 라벨 배경
            (label_w, label_h), _ = cv2.getTextSize(
                label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2
            )
            cv2.rectangle(
                output,
                (x1, y1 - label_h - 10),
                (x1 + label_w + 10, y1),
                (0, 255, 0),
                -1
            )

            # 라벨 텍스트
            cv2.putText(
                output,
                label,
                (x1 + 5, y1 - 5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 0),
                2
            )

        return output

    def set_confidence(self, confidence: float):
        """신뢰도 임계값 설정"""
        self._confidence = max(0.0, min(1.0, confidence))

    @property
    def confidence(self) -> float:
        return self._confidence

    @property
    def model_info(self) -> dict:
        """모델 정보 반환"""
        return {
            'model_path': self._model_path,
            'confidence': self._confidence,
            'device': self._device
        }

    def release(self):
        """리소스 해제"""
        self._model = None

    def __del__(self):
        """소멸자"""
        self.release()
