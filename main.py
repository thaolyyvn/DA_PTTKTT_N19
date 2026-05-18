from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineProfile

from Interface import Ui_MainWindow
from PyQt6 import QtWidgets
import sys


if __name__ == "__main__":

    app = QtWidgets.QApplication(sys.argv)

    # Khởi tạo WebEngine profile
    profile = QWebEngineProfile.defaultProfile()

    MainWindow = QtWidgets.QMainWindow()

    ui = Ui_MainWindow()

    ui.setupUi(MainWindow)

    MainWindow.show()

    sys.exit(app.exec())