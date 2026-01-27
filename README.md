# Bird Detector - 실시간 조류 탐지 애플리케이션

YOLOv8 기반 실시간 조류(새) 탐지 데스크톱 애플리케이션

## 기능

- 동영상 파일에서 실시간 조류 탐지
- CCTV/웹캠 스트림 지원 (예정)
- 바운딩 박스 및 신뢰도 표시
- 탐지 결과 실시간 시각화

## 설치

```bash
# 가상환경 생성
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt
```

## 실행

```bash
python main.py
```

## 샘플 동영상 다운로드

```bash
python download_sample.py
```

## 단축키

| 키 | 기능 |
|----|------|
| Space | 재생/일시정지 |
| ← | 5초 뒤로 |
| → | 5초 앞으로 |
| Cmd+O | 파일 열기 |
| Cmd+Q | 종료 |

## 기술 스택

- Python 3.10+
- PyQt6: GUI
- OpenCV: 영상 처리
- Ultralytics YOLOv8: 객체 탐지
- NumPy: 수치 계산

## 라이선스

MIT License
