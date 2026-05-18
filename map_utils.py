import os
import tempfile
import folium
import matplotlib.pyplot as plt
from PyQt6.QtWidgets import QMainWindow, QVBoxLayout, QWidget
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QUrl

# =========================================================
# VẼ BẢN ĐỒ MATPLOTLIB
# =========================================================
def drawMap(tourmanager, best_path):
    if best_path is None:
        print("Lỗi: chưa có best_path")
        return

    plt.figure(figsize=(10, 8))
    print("Đang vẽ Matplotlib map...")

    # Vẽ điểm và đánh số
    for i in range(best_path.tour_size()):
        city = best_path.get_city(i)
        x, y = city.getLongitude(), city.getLatitude()
        plt.plot(x, y, "ro")
        plt.text(x, y, str(city.getID()))

    # Vẽ đường
    for i in range(best_path.tour_size() - 1):
        city1 = best_path.get_city(i)
        city2 = best_path.get_city(i + 1)
        plt.plot([city1.getLongitude(), city2.getLongitude()],
                 [city1.getLatitude(), city2.getLatitude()],
                 "b-")

    # Nối cuối -> đầu
    first = best_path.get_city(0)
    last = best_path.get_city(best_path.tour_size() - 1)
    plt.plot([last.getLongitude(), first.getLongitude()],
             [last.getLatitude(), first.getLatitude()],
             "g--")

    plt.title("Bản đồ tối ưu Hà Nội")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.grid(True)
    plt.show(block=False)
    print("Đã hiển thị Matplotlib map")


# =========================================================
# FOLIUM WINDOW TRONG PYQT
# =========================================================
class HCMMapWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.init_ui()

    # =====================================================
    # UI
    # =====================================================
    def init_ui(self):
        self.setWindowTitle("Bản đồ Hà Nội")
        self.setGeometry(300, 100, 1200, 800)

        # QWebEngineView
        self.map_widget = QWebEngineView()
        layout = QVBoxLayout()
        layout.addWidget(self.map_widget)
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    # =====================================================
    # VẼ MAP FOLIUM
    # =====================================================
    def draw(self, best_path):
        if best_path is None:
            print("best_path = None")
            return

        print("Đang vẽ Folium map...")

        # Tạo map mới mỗi lần
        hanoi_center = [21.0285, 105.8542]
        map_ = folium.Map(location=hanoi_center, zoom_start=11, tiles="OpenStreetMap")

        path_coords = []

        # Vẽ marker
        for cityIndex in range(best_path.tour_size()):
            city = best_path.get_city(cityIndex)
            coords = [city.getLatitude(), city.getLongitude()]
            path_coords.append(coords)

            color = 'red' if cityIndex == 0 or cityIndex == best_path.tour_size() - 1 else 'blue'

            folium.Marker(
                location=coords,
                popup=f"City {city.getID()}",
                icon=folium.Icon(color=color, icon='info-sign')
            ).add_to(map_)

        # Vẽ đường
        folium.PolyLine(locations=path_coords, color='red', weight=4, opacity=0.8).add_to(map_)
        map_.fit_bounds(path_coords)

        # Lưu HTML tạm
        temp_file = os.path.join(tempfile.gettempdir(), "hanoi_map.html")
        map_.save(temp_file)
        print("Map saved:", temp_file)

        # Load vào QWebEngineView
        with open(temp_file, "r", encoding="utf-8") as f:
            html = f.read()

        self.map_widget.setHtml(html)
        print("Map loaded into QWebEngineView")