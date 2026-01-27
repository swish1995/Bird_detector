# Bird Detector 아키텍처

> 📅 마지막 갱신: 2026-01-27
> 🔍 소스: 코드베이스 자동 분석

## 시스템 개요

```
┌─────────────────────────────────────────────────────────────┐
│                      MainWindow                              │
├─────────────────────────────┬───────────────────────────────┤
│      PlayerWidget           │      DetectionWidget          │
│  ┌───────────────────┐      │  ┌───────────────────────────┤
│  │   VideoPlayer     │      │  │   BirdDetector (YOLOv8)   │
│  │   (OpenCV)        │──────│──│   + 바운딩 박스 표시      │
│  └───────────────────┘      │  └───────────────────────────┤
└─────────────────────────────┴───────────────────────────────┘
                │                           │
                ▼                           ▼
        ┌───────────────┐           ┌───────────────┐
        │  VideoPlayer  │           │ BirdDetector  │
        │   (Core)      │           │  (YOLOv8)     │
        └───────────────┘           └───────────────┘
```

## 레이어 구조

### UI Layer (`src/ui/`)

| 컴포넌트 | 파일 | 역할 |
|----------|------|------|
| MainWindow | `main_window.py` | 메인 윈도우, 2패널 레이아웃 |
| PlayerWidget | `player_widget.py` | 영상 재생 컨트롤 |
| DetectionWidget | `detection_widget.py` | 탐지 결과 시각화 |

### Core Layer (`src/core/`)

| 컴포넌트 | 파일 | 역할 |
|----------|------|------|
| VideoPlayer | `video_player.py` | OpenCV 영상 재생 |
| BirdDetector | `bird_detector.py` | YOLOv8 조류 탐지 |

## 디렉토리 구조

```
bird-detector/
├── main.py                 # 앱 진입점
├── requirements.txt        # 의존성
├── download_sample.py      # 샘플 다운로드
├── README.md               # 프로젝트 설명
├── yolov8n.pt             # YOLO nano 모델
├── yolov8s.pt             # YOLO small 모델
├── src/
│   ├── __init__.py
│   ├── core/
│   │   ├── video_player.py     # 영상 재생
│   │   └── bird_detector.py    # 조류 탐지
│   ├── ui/
│   │   ├── main_window.py      # 메인 윈도우
│   │   ├── player_widget.py    # 플레이어
│   │   └── detection_widget.py # 탐지 결과
│   └── utils/
│       └── __init__.py
├── samples/                # 샘플 동영상
├── models/                 # 모델 저장소
├── tests/                  # 테스트 코드
└── docs/                   # 문서
```

## 데이터 흐름

```
1. 사용자가 동영상 파일 열기
   └── MainWindow._open_file()
       └── PlayerWidget.load_video()
           └── VideoPlayer.load()

2. 재생 버튼 클릭
   └── PlayerWidget.play()
       └── VideoPlayer.play()
       └── QTimer 시작

3. 타이머 콜백 (프레임마다)
   └── PlayerWidget._on_timer()
       └── VideoPlayer.read_frame()
       └── frame_changed 시그널 발생
           └── DetectionWidget.process_frame()
               └── BirdDetector.detect()
               └── BirdDetector.draw_detections()
               └── 화면에 결과 표시
```

## 주요 클래스

### BirdDetector

```python
class BirdDetector:
    """YOLOv8 기반 조류 탐지"""

    BIRD_CLASS_ID = 14  # COCO 데이터셋 bird 클래스

    def __init__(
        self,
        model_path: str = 'yolov8s.pt',
        confidence: float = 0.25,
        imgsz: int = 1280,
        max_det: int = 300
    ):
        """초기화"""

    def detect(self, frame: np.ndarray) -> DetectionResult:
        """프레임에서 조류 탐지"""
        # bird 클래스만 필터링
        # DetectionResult 반환

    def draw_detections(self, frame, result) -> np.ndarray:
        """바운딩 박스 그리기"""
```

### DetectionResult

```python
@dataclass
class DetectionResult:
    detected: bool          # 탐지 여부
    count: int              # 탐지된 조류 수
    boxes: List[BoundingBox]  # 바운딩 박스
    confidences: List[float]  # 신뢰도
    class_names: List[str]   # 클래스명
    inference_time: float    # 추론 시간 (ms)
```

### BoundingBox

```python
@dataclass
class BoundingBox:
    x1: float  # 좌상단 x
    y1: float  # 좌상단 y
    x2: float  # 우하단 x
    y2: float  # 우하단 y

    @property
    def area(self) -> float:
        """박스 면적"""

    @property
    def center(self) -> tuple:
        """박스 중심점"""
```

## YOLO 모델 비교

| 모델 | 크기 | 속도 | 정확도 | 용도 |
|------|------|------|--------|------|
| yolov8n.pt | 6MB | 빠름 | 낮음 | 실시간 (저사양) |
| yolov8s.pt | 22MB | 중간 | 중간 | 실시간 (권장) |
| yolov8m.pt | 50MB | 느림 | 높음 | 정확도 우선 |

## COCO 클래스 (관련)

| ID | 클래스 | 설명 |
|----|--------|------|
| 14 | bird | 새 (탐지 대상) |
| 15 | cat | 고양이 |
| 16 | dog | 개 |
