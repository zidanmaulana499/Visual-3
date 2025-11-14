# main.py
import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QMdiArea, QMdiSubWindow,
    QMessageBox, QWidget
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction  # <-- PENTING: QAction dari QtGui, bukan QtWidgets

# import form-form kamu
from pelanggan import PelangganWidget as PelangganForm
from produk import ProdukForm
from transaksi import TransaksiForm
from supplier import supplier as SupplierClass

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Aplikasi - Halaman Utama")
        self.resize(1024, 700)

        self.mdi = QMdiArea()
        self.setCentralWidget(self.mdi)

        self._create_menus()

    def _create_menus(self):
        menubar = self.menuBar()
        master_menu = menubar.addMenu("Master")

        for name, label in [("pelanggan","Pelanggan"), ("produk","Produk"),
                            ("supplier","Supplier"), ("transaksi","Transaksi")]:
            act = QAction(label, self)
            act.triggered.connect(lambda checked=False, n=name: self.open_form(n))
            master_menu.addAction(act)

        window_menu = menubar.addMenu("Window")
        cascade = QAction("Cascade", self)
        cascade.triggered.connect(self.mdi.cascadeSubWindows)
        window_menu.addAction(cascade)
        tile = QAction("Tile", self)
        tile.triggered.connect(self.mdi.tileSubWindows)
        window_menu.addAction(tile)

    def open_form(self, name: str):
        try:
            widget = None
            if name == "pelanggan":
                widget = PelangganForm()
            elif name == "produk":
                widget = ProdukForm()
            elif name == "transaksi":
                widget = TransaksiForm()
            elif name == "supplier":
                sup = SupplierClass()
                # coba panggil setup dengan berbagai kemungkinan tanda tangan
                res = None
                try:
                    res = sup.setup(None)
                except TypeError:
                    try:
                        res = sup.setup()
                    except Exception:
                        res = None
                except Exception:
                    # biarkan lanjut untuk checking atribut sup
                    res = None

                # pilih widget yang akan ditampilkan
                if isinstance(res, QWidget):
                    widget = res
                elif hasattr(sup, "ui") and isinstance(getattr(sup, "ui"), QWidget):
                    widget = sup.ui
                elif isinstance(sup, QWidget):
                    widget = sup
                else:
                    raise RuntimeError("Tidak menemukan widget dari supplier (res / sup.ui / sup)")

            else:
                QMessageBox.information(self, "Info", f"Form '{name}' belum diimplementasikan.")
                return

            if not isinstance(widget, QWidget):
                QMessageBox.critical(self, "Error", f"Objek yang akan ditampilkan bukan widget: {type(widget)}")
                return

            sub = QMdiSubWindow()
            sub.setWidget(widget)
            sub.setAttribute(Qt.WA_DeleteOnClose, True)
            sub.setWindowTitle(widget.windowTitle() or name.capitalize())
            self.mdi.addSubWindow(sub)
            sub.show()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal membuka form '{name}':\n{e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    mw = MainWindow()
    mw.showMaximized()
    sys.exit(app.exec())
