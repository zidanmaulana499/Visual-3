# transaksi.py
import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QHBoxLayout,
    QComboBox, QDateEdit, QTableWidget, QTableWidgetItem,
    QLineEdit, QDoubleSpinBox, QPushButton, QMessageBox,
    QAbstractItemView
)
from PySide6.QtCore import Qt, QDate

class TransaksiForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("FORM TRANSAKSI")
        self.resize(800, 500)

        main_layout = QVBoxLayout(self)

        # Judul
        title = QLabel("FORM TRANSAKSI")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-weight: bold; font-size: 18px;")
        main_layout.addWidget(title)

        # Baris atas: Pilih Pelanggan + Tanggal
        row_top = QHBoxLayout()
        row_top.addWidget(QLabel("Pilih Pelanggan:"))
        self.cbPelanggan = QComboBox()
        self.cbPelanggan.addItems(["-- Pilih --", "PT. Satu", "CV. Dua", "Ibu Toko"])
        row_top.addWidget(self.cbPelanggan)

        row_top.addSpacing(20)
        row_top.addWidget(QLabel("Tanggal Transaksi:"))
        self.dateTransaksi = QDateEdit()
        self.dateTransaksi.setCalendarPopup(True)
        self.dateTransaksi.setDate(QDate.currentDate())
        row_top.addWidget(self.dateTransaksi)

        main_layout.addLayout(row_top)

        # Input item + tombol
        input_row = QHBoxLayout()
        input_row.addWidget(QLabel("Nama Barang:"))
        self.leNama = QLineEdit()
        self.leNama.setPlaceholderText("Masukkan nama barang")
        input_row.addWidget(self.leNama)

        input_row.addWidget(QLabel("Harga:"))
        self.sbHarga = QDoubleSpinBox()
        self.sbHarga.setPrefix("Rp ")
        self.sbHarga.setMaximum(10_000_000_000)
        self.sbHarga.setDecimals(0)
        self.sbHarga.setValue(0)
        input_row.addWidget(self.sbHarga)

        self.btnTambah = QPushButton("Tambah")
        input_row.addWidget(self.btnTambah)

        self.btnHapus = QPushButton("Hapus")
        input_row.addWidget(self.btnHapus)

        main_layout.addLayout(input_row)

        # Tabel item
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["No", "Nama Barang", "Harga"])
        self.table.horizontalHeader().setStretchLastSection(True)
        # Jangan pakai self.table.SelectRows (bisa menyebabkan AttributeError pada beberapa import)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        main_layout.addWidget(self.table)

        # Koneksi
        self.btnTambah.clicked.connect(self.add_item)
        self.btnHapus.clicked.connect(self.delete_selected)

    def add_item(self):
        nama = self.leNama.text().strip()
        harga = int(self.sbHarga.value())

        if not nama:
            QMessageBox.warning(self, "Validasi", "Nama barang harus diisi.")
            return

        row = self.table.rowCount()
        self.table.insertRow(row)

        item_no = QTableWidgetItem(str(row + 1))
        item_no.setTextAlignment(Qt.AlignCenter)
        self.table.setItem(row, 0, item_no)

        item_nama = QTableWidgetItem(nama)
        self.table.setItem(row, 1, item_nama)

        item_harga = QTableWidgetItem(f"{harga:,}".replace(",", "."))
        item_harga.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.table.setItem(row, 2, item_harga)

        self.leNama.clear()
        self.sbHarga.setValue(0)

    def delete_selected(self):
        selected_rows = sorted({idx.row() for idx in self.table.selectionModel().selectedIndexes()}, reverse=True)
        if not selected_rows:
            QMessageBox.information(self, "Hapus", "Pilih baris yang ingin dihapus.")
            return

        for row in selected_rows:
            self.table.removeRow(row)

        # Reindex kolom No
        for r in range(self.table.rowCount()):
            it = QTableWidgetItem(str(r + 1))
            it.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(r, 0, it)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = TransaksiForm()
    win.show()
    sys.exit(app.exec())
