# Bird Detector 사용법

> 📅 마지막 갱신: 2026-01-27

## 설치

### 1. 저장소 클론

```bash
git clone https://github.com/swish1995/Safety_Doc.git
cd Safety_Doc
git checkout bird-detector
cd bird-detector
```

### 2. 가상환경 설정

```bash
# 가상환경 생성
python -m venv venv

# 활성화 (macOS/Linux)
source venv/bin/activate

# 활성화 (Windows)
venv\Scripts\activate
```

### 3. 의존성 설치

```bash
pip install -r requirements.txt
```

### 4. 실행

```bash
python main.py
```

## 첫 실행 시 주의사항

- YOLOv8 모델이 없으면 자동 다운로드 (인터넷 필요)
- 첫 추론 시 모델 로딩으로 몇 초 대기

## 사용 방법

### 동영상 열기

1. **메뉴**: 파일 → 열기 (Cmd+O / Ctrl+O)
2. **버튼**: "파일 열기" 버튼 클릭
3. **드래그 앤 드롭**: 동영상 파일을 창에 드롭

### 지원 형식

- MP4 (.mp4)
- AVI (.avi)
- MOV (.mov)
- MKV (.mkv)

### 재생 컨트롤

| 동작 | 방법 |
|------|------|
| 재생/일시정지 | Space 또는 ▶/⏸ 버튼 |
| 정지 | ■ 버튼 |
| 5초 뒤로 | ← 화살표 |
| 5초 앞으로 | → 화살표 |
| 위치 이동 | 시크바 드래그 |

## 화면 구성

```
┌─────────────────────────────────────────────────────────────┐
│  [파일 열기]                                    메뉴바      │
├─────────────────────────────┬───────────────────────────────┤
│                             │  조류 탐지됨: 5마리           │
│                             │  (평균 신뢰도: 87.3%)         │
│       동영상 재생           ├───────────────────────────────┤
│                             │                               │
│                             │   [바운딩 박스가 그려진       │
│                             │    탐지 결과 이미지]          │
│                             │                               │
├─────────────────────────────┼───────────────────────────────┤
│  [▶] [⏸] [■]  00:00 ═══════│  추론 시간: 45.2ms            │
└─────────────────────────────┴───────────────────────────────┘
```

### 왼쪽 패널: 동영상 플레이어
- 원본 동영상 재생
- 재생 컨트롤 (재생/일시정지/정지)
- 시크바 및 시간 표시

### 오른쪽 패널: 탐지 결과
- 탐지된 조류 수 및 평균 신뢰도
- 바운딩 박스가 그려진 프레임
- 추론 시간 표시

## 샘플 동영상

### 포함된 샘플

프로젝트에 테스트용 샘플 동영상이 포함되어 있습니다:
- `138891-770540401_medium.mp4`
- `180667-864967628_medium.mp4`

### 추가 샘플 다운로드

```bash
python download_sample.py
```

### 직접 다운로드

무료 새 동영상 사이트:
- [Pexels](https://www.pexels.com/search/videos/birds/)
- [Pixabay](https://pixabay.com/videos/search/birds/)

검색 키워드: `birds flying`, `flock of birds`, `bird feeder`

## 탐지 설정 변경

`src/core/bird_detector.py`에서 설정 변경:

```python
class BirdDetector:
    def __init__(
        self,
        model_path: str = 'yolov8s.pt',  # 모델 변경
        confidence: float = 0.25,         # 신뢰도 (낮을수록 더 많이 탐지)
        imgsz: int = 1280,                # 입력 크기 (클수록 정확)
        max_det: int = 300                # 최대 탐지 수
    ):
```

### 신뢰도 조절

| 값 | 효과 |
|----|------|
| 0.5 | 확실한 것만 탐지 (적게) |
| 0.25 | 균형 (기본값) |
| 0.1 | 많이 탐지 (오탐 증가) |

### 모델 선택

| 모델 | 속도 | 정확도 | 권장 |
|------|------|--------|------|
| yolov8n.pt | 빠름 | 낮음 | 저사양 PC |
| yolov8s.pt | 중간 | 중간 | 기본 권장 |
| yolov8m.pt | 느림 | 높음 | 고정밀 필요 시 |

## 문제 해결

### YOLO 모델 로딩 실패

```bash
# ultralytics 재설치
pip install --upgrade ultralytics
```

### GPU 메모리 부족

```python
# bird_detector.py에서 CPU 강제 사용
device='cpu'
```

### 탐지 안 됨

1. 신뢰도 낮추기 (0.25 → 0.1)
2. 입력 크기 늘리기 (1280 → 1920)
3. 새가 너무 작으면 탐지 어려움

### 느린 속도

1. 모델 변경 (yolov8s → yolov8n)
2. 입력 크기 줄이기 (1280 → 640)
3. GPU 사용 확인

## RTSP 스트림 (CCTV)

향후 지원 예정:

```python
# 예시 (미구현)
cap = cv2.VideoCapture("rtsp://username:password@ip:port/stream")
```

## 개발자 가이드

### 테스트 실행

```bash
pytest tests/ -v
```

### 모든 클래스 탐지 (bird 외)

```python
# bird_detector.py의 detect() 메서드에서
result = self._bird_detector.detect(frame, filter_bird_only=False)
```

이렇게 하면 COCO 80개 클래스 전체 탐지
