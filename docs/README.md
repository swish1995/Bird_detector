# Bird Detector 문서

> 📅 마지막 갱신: 2026-01-27
> 🔍 소스: 코드베이스 자동 분석

## 프로젝트 개요

**Bird Detector**는 YOLOv8 기반 실시간 조류(새) 탐지 데스크톱 애플리케이션입니다. 동영상 또는 CCTV 스트림에서 새를 자동으로 탐지하고 바운딩 박스로 표시합니다.

## 주요 기능

- 실시간 동영상/CCTV 스트림에서 조류 탐지
- YOLOv8 기반 객체 인식 (COCO bird 클래스)
- 바운딩 박스 및 신뢰도 표시
- 탐지 결과 실시간 시각화
- 다중 조류 동시 탐지 지원

## 문서 목록

| 문서 | 설명 |
|------|------|
| [아키텍처](./architecture.md) | 시스템 구조 및 컴포넌트 |
| [기술 스택](./tech-stack.md) | 사용 기술 및 의존성 |
| [사용법](./usage.md) | 설치 및 실행 가이드 |

## 빠른 시작

```bash
# 가상환경 생성
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt

# 실행
python main.py
```

## 단축키

| 키 | 기능 |
|----|------|
| Space | 재생/일시정지 |
| ← | 5초 뒤로 |
| → | 5초 앞으로 |
| Cmd+O | 파일 열기 |
| Cmd+Q | 종료 |

## 탐지 설정

| 항목 | 기본값 | 설명 |
|------|--------|------|
| 모델 | yolov8s.pt | YOLOv8 Small 모델 |
| 신뢰도 | 0.25 | 탐지 신뢰도 임계값 |
| 입력 크기 | 1280 | 추론 이미지 크기 |
| 최대 탐지 | 300 | 프레임당 최대 탐지 수 |
