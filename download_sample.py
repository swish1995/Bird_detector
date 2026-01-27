#!/usr/bin/env python3
"""샘플 동영상 다운로드 스크립트

Pexels에서 무료 조류 동영상을 다운로드합니다.
"""
import os
import urllib.request
import ssl

# SSL 인증서 검증 비활성화 (일부 환경에서 필요)
ssl._create_default_https_context = ssl._create_unverified_context

# 샘플 디렉토리
SAMPLES_DIR = os.path.join(os.path.dirname(__file__), "samples")

# 무료 샘플 동영상 목록 (Pexels / Pixabay 직접 링크)
# 참고: 실제 다운로드 링크는 변경될 수 있음
SAMPLE_VIDEOS = [
    # Pixabay 무료 동영상 (새)
    {
        "name": "birds_flying.mp4",
        "url": "https://cdn.pixabay.com/video/2019/06/07/24224-341708893_large.mp4",
        "description": "하늘을 나는 새떼"
    },
    {
        "name": "bird_feeder.mp4",
        "url": "https://cdn.pixabay.com/video/2020/05/25/40069-425682778_large.mp4",
        "description": "새 모이통의 새"
    },
]


def download_video(url: str, filename: str) -> bool:
    """동영상 다운로드"""
    filepath = os.path.join(SAMPLES_DIR, filename)

    if os.path.exists(filepath):
        print(f"이미 존재함: {filename}")
        return True

    try:
        print(f"다운로드 중: {filename}...")
        urllib.request.urlretrieve(url, filepath)
        print(f"완료: {filename}")
        return True
    except Exception as e:
        print(f"다운로드 실패 ({filename}): {e}")
        return False


def main():
    """메인 함수"""
    # 샘플 디렉토리 생성
    os.makedirs(SAMPLES_DIR, exist_ok=True)

    print("=" * 50)
    print("조류 탐지용 샘플 동영상 다운로드")
    print("=" * 50)
    print()

    success_count = 0
    for video in SAMPLE_VIDEOS:
        if download_video(video["url"], video["name"]):
            success_count += 1
            print(f"  - {video['description']}")
        print()

    print("=" * 50)
    print(f"다운로드 완료: {success_count}/{len(SAMPLE_VIDEOS)}개")
    print(f"저장 위치: {SAMPLES_DIR}")
    print("=" * 50)

    # 수동 다운로드 안내
    print()
    print("추가 샘플 동영상이 필요하면 아래 사이트에서 다운로드하세요:")
    print("  - Pexels: https://www.pexels.com/search/videos/birds/")
    print("  - Pixabay: https://pixabay.com/videos/search/birds/")
    print()
    print("'birds' 또는 'bird flying' 으로 검색하세요.")


if __name__ == "__main__":
    main()
