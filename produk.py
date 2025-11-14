# produk.py
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem, QMessageBox
)
from PySide6.QtCore import Qt

class ProdukForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Produk")
        self.resize(700, 450)

        # State
        self._selected_row = None

        # Layout utama
        main_layout = QVBoxLayout(self)

        # Judul kecil
        main_layout.addWidget(QLabel("<b>Form Produk</b>"))

        # Form input (kode, nama, harga, jumlah)
        form_layout = QFormLayout()
        self.editKode = QLineEdit()
        self.editKode.setObjectName("editKode")
        form_layout.addRow("Kode Produk", self.editKode)

        self.editNama = QLineEdit()
        self.editNama.setObjectName("editNama")
        form_layout.addRow("Nama Produk", self.editNama)

        self.editHarga = QLineEdit()
        self.editHarga.setObjectName("editHarga")
        self.editHarga.setPlaceholderText("0")
        form_layout.addRow("Harga", self.editHarga)

        self.editJumlah = QLineEdit()
        self.editJumlah.setObjectName("editJumlah")
        self.editJumlah.setPlaceholderText("0")
        form_layout.addRow("Jumlah", self.editJumlah)

        main_layout.addLayout(form_layout)

        # Tombol aksi (Simpan, Edit, Hapus)
        btn_layout = QHBoxLayout()
        self.btnSimpan = QPushButton("Simpan")
        self.btnSimpan.setObjectName("btnSimpan")
        self.btnSimpan.clicked.connect(self.save_produk)
        btn_layout.addWidget(self.btnSimpan)

        self.btnEdit = QPushButton("Edit")
        self.btnEdit.setObjectName("btnEdit")
        self.btnEdit.clicked.connect(self.edit_produk)
        self.btnEdit.setEnabled(False)
        btn_layout.addWidget(self.btnEdit)

        self.btnHapus = QPushButton("Hapus")
        self.btnHapus.setObjectName("btnHapus")
        self.btnHapus.clicked.connect(self.delete_produk)
        self.btnHapus.setEnabled(False)
        btn_layout.addWidget(self.btnHapus)

        btn_layout.addStretch()
        main_layout.addLayout(btn_layout)

        # Tabel produk
        self.table = QTableWidget(0, 4)
        self.table.setObjectName("tableProduk")
        self.table.setHorizontalHeaderLabels(["Kode", "Nama", "Harga", "Jumlah"])
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.cellClicked.connect(self._on_table_cell_clicked)
        main_layout.addWidget(self.table)

    def _validate_inputs(self):
        kode = self.editKode.text().strip()
        nama = self.editNama.text().strip()
        harga = self.editHarga.text().strip()
        jumlah = self.editJumlah.text().strip()
        if not kode or not nama:
            QMessageBox.warning(self, "Validasi", "Kode dan Nama harus diisi.")
            return None
        # konversi harga dan jumlah ke integer jika mungkin
        try:
            harga_val = int(harga) if harga else 0
        except ValueError:
            QMessageBox.warning(self, "Validasi", "Harga harus berupa angka.")
            return None
        try:
            jumlah_val = int(jumlah) if jumlah else 0
        except ValueError:
            QMessageBox.warning(self, "Validasi", "Jumlah harus berupa angka.")
            return None
        return kode, nama, str(harga_val), str(jumlah_val)

    def save_produk(self):
        validated = self._validate_inputs()
        if not validated:
            return
        kode, nama, harga, jumlah = validated
        # Cek apakah kode sudah ada (simple check)
        for r in range(self.table.rowCount()):
            if self.table.item(r, 0).text() == kode:
                QMessageBox.warning(self, "Duplikat", "Kode produk sudah ada.")
                return

        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QTableWidgetItem(kode))
        self.table.setItem(row, 1, QTableWidgetItem(nama))
        self.table.setItem(row, 2, QTableWidgetItem(harga))
        self.table.setItem(row, 3, QTableWidgetItem(jumlah))

        # reset form
        self.editKode.clear()
        self.editNama.clear()
        self.editHarga.clear()
        self.editJumlah.clear()
        self._clear_selection()

    def edit_produk(self):
        if self._selected_row is None:
            return
        validated = self._validate_inputs()
        if not validated:
            return
        kode, nama, harga, jumlah = validated

        # Jika ubah kode, pastikan tidak bentrok dengan baris lain
        for r in range(self.table.rowCount()):
            if r != self._selected_row and self.table.item(r, 0).text() == kode:
                QMessageBox.warning(self, "Duplikat", "Kode produk sudah ada di baris lain.")
                return

        self.table.setItem(self._selected_row, 0, QTableWidgetItem(kode))
        self.table.setItem(self._selected_row, 1, QTableWidgetItem(nama))
        self.table.setItem(self._selected_row, 2, QTableWidgetItem(harga))
        self.table.setItem(self._selected_row, 3, QTableWidgetItem(jumlah))

        # reset
        self.editKode.clear()
        self.editNama.clear()
        self.editHarga.clear()
        self.editJumlah.clear()
        self._clear_selection()

    def delete_produk(self):
        if self._selected_row is None:
            return
        confirm = QMessageBox.question(self, "Hapus", "Yakin ingin menghapus data ini?")
        if confirm == QMessageBox.StandardButton.Yes:
            self.table.removeRow(self._selected_row)
            self._clear_selection()

    def _on_table_cell_clicked(self, row, column):
        # isi form berdasarkan baris yang diklik
        self._selected_row = row
        self.editKode.setText(self.table.item(row, 0).text())
        self.editNama.setText(self.table.item(row, 1).text())
        self.editHarga.setText(self.table.item(row, 2).text())
        self.editJumlah.setText(self.table.item(row, 3).text())
        self.btnEdit.setEnabled(True)
        self.btnHapus.setEnabled(True)

    def _clear_selection(self):
        self._selected_row = None
        self.table.clearSelection()
        self.btnEdit.setEnabled(False)
        self.btnHapus.setEnabled(False)
