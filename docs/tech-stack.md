# Bird Detector 기술 스택

> 📅 마지막 갱신: 2026-01-27
> 🔍 소스: requirements.txt

## 런타임 의존성

| 패키지 | 버전 | 카테고리 | 용도 |
|--------|------|----------|------|
| PyQt6 | >=6.6.0 | GUI | 크로스 플랫폼 데스크톱 UI |
| opencv-python | >=4.8.0 | 영상처리 | 동영상 로드 및 프레임 처리 |
| ultralytics | >=8.0.0 | ML | YOLOv8 객체 탐지 |
| numpy | >=1.24.0 | 수치계산 | 배열 연산 |

## 개발 의존성

| 패키지 | 버전 | 용도 |
|--------|------|------|
| pytest | >=7.0.0 | 단위 테스트 |
| pytest-qt | >=4.2.0 | PyQt 위젯 테스트 |
| pytest-cov | >=4.0.0 | 테스트 커버리지 |

## Ultralytics (YOLOv8) 추가 의존성

ultralytics 패키지 설치 시 자동 설치:

| 패키지 | 용도 |
|--------|------|
| torch | PyTorch 딥러닝 프레임워크 |
| torchvision | 이미지 처리 |
| pillow | 이미지 I/O |
| matplotlib | 시각화 |
| scipy | 과학 계산 |
| pyyaml | YAML 파싱 |

## 기술 선택 이유

### PyQt6
- **선택 이유**: 크로스 플랫폼 지원, Skeleton Analyzer와 동일한 UI 프레임워크
- **대안**: Tkinter, PySide6, Electron

### OpenCV
- **선택 이유**: 영상 처리 표준, RTSP 스트림 지원
- **대안**: FFmpeg, MoviePy

### Ultralytics YOLOv8
- **선택 이유**: 최신 YOLO 버전, 사용 편의성, 높은 정확도
- **대안**: YOLOv5, Detectron2, TensorFlow Object Detection

### COCO 사전학습 모델
- **선택 이유**: 80개 클래스 포함 (bird 클래스 ID: 14)
- **대안**: 커스텀 학습 모델 (Roboflow 데이터셋)

## 시스템 요구사항

### 최소 사양
- Python 3.9+
- RAM 8GB
- CPU: 쿼드코어

### 권장 사양
- Python 3.10+
- RAM 16GB
- GPU: CUDA 지원 (NVIDIA)

### GPU 가속

```bash
# CUDA 지원 확인
python -c "import torch; print(torch.cuda.is_available())"

# GPU 사용 시 자동 감지
# CPU 전용 모드도 지원 (속도 저하)
```

## 모델 파일

| 파일 | 크기 | 설명 |
|------|------|------|
| yolov8n.pt | 6.2MB | Nano 모델 (빠름, 낮은 정확도) |
| yolov8s.pt | 22MB | Small 모델 (권장) |

## 지원 플랫폼

| 플랫폼 | 지원 | 비고 |
|--------|------|------|
| Windows 10/11 | ✅ | CUDA 지원 |
| macOS 12+ | ✅ | MPS 가속 (Apple Silicon) |
| Linux (Ubuntu 20.04+) | ✅ | CUDA 지원 |

## 빌드 도구

```bash
# 개발 환경
python -m venv venv
pip install -r requirements.txt

# 테스트
pytest tests/ -v

# 샘플 동영상 다운로드
python download_sample.py
```

## 성능 최적화 옵션

| 옵션 | 기본값 | 설명 |
|------|--------|------|
| imgsz | 1280 | 입력 이미지 크기 (클수록 정확, 느림) |
| conf | 0.25 | 신뢰도 임계값 (낮을수록 더 많이 탐지) |
| max_det | 300 | 프레임당 최대 탐지 수 |
| device | auto | cpu/cuda/mps 자동 선택 |
