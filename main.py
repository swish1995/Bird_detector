#!/usr/bin/env python3
"""Bird Detector - 실시간 조류 탐지 애플리케이션"""
import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt, QEvent

from src.ui.main_window import MainWindow


class SpaceKeyFilter:
    """스페이스바 필터 (전역 단축키)"""

    def __init__(self, main_window):
        self.main_window = main_window

    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.KeyPress:
            if event.key() == Qt.Key.Key_Space:
                self.main_window.player_widget.toggle_play()
                return True
        return False


def main():
    """앱 진입점"""
    app = QApplication(sys.argv)

    # 앱 정보
    app.setApplicationName("Bird Detector")
    app.setOrganizationName("BirdDetector")

    # 다크 테마 스타일시트
    app.setStyleSheet("""
        QMainWindow {
            background-color: #2d2d2d;
        }
        QWidget {
            background-color: #2d2d2d;
            color: #ffffff;
        }
        QMenuBar {
            background-color: #333333;
            color: #ffffff;
        }
        QMenuBar::item:selected {
            background-color: #4a4a4a;
        }
        QMenu {
            background-color: #333333;
            color: #ffffff;
        }
        QMenu::item:selected {
            background-color: #4a4a4a;
        }
        QStatusBar {
            background-color: #333333;
            color: #aaaaaa;
        }
        QSplitter::handle {
            background-color: #404040;
        }
    """)

    # 메인 윈도우 생성
    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
