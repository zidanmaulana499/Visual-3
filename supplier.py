# supplier.py
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QTableWidget,
    QTableWidgetItem, QHBoxLayout, QMessageBox, QTextEdit
)
from PySide6.QtCore import Qt

class supplier(QWidget):
    """
    Kelas supplier agar cocok dengan pemanggilan di main.py:
    sup = SupplierClass()
    res = sup.setup(None)  # atau sup.setup()
    sup.ui (opsional)
    """
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = None
        # build UI programatis (jika ada ui_supplier.py, Anda bisa modifikasi agar menggunakan itu)
        self._build_ui()
        self.setWindowTitle("Supplier")

    def _build_ui(self):
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Daftar Supplier"))

        form_layout = QHBoxLayout()
        self.leName = QLineEdit()
        self.leName.setPlaceholderText("Nama Supplier")
        self.lePhone = QLineEdit()
        self.lePhone.setPlaceholderText("Telepon")
        form_layout.addWidget(self.leName)
        form_layout.addWidget(self.lePhone)

        layout.addLayout(form_layout)

        btn_layout = QHBoxLayout()
        self.btnAdd = QPushButton("Tambah")
        self.btnEdit = QPushButton("Edit")
        self.btnDelete = QPushButton("Hapus")
        btn_layout.addWidget(self.btnAdd)
        btn_layout.addWidget(self.btnEdit)
        btn_layout.addWidget(self.btnDelete)
        layout.addLayout(btn_layout)

        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["ID", "Nama", "Telepon"])
        layout.addWidget(self.table)

        # koneksi
        self.btnAdd.clicked.connect(self.add_supplier)
        self.btnEdit.clicked.connect(self.edit_supplier)
        self.btnDelete.clicked.connect(self.delete_supplier)

    def setup(self, parent=None):
        # agar main.py dapat memanggil setup() dan menerima QWidget
        # simpan juga referensi di self.ui supaya main.py bisa mendeteksi
        self.ui = self
        return self

    def add_supplier(self):
        name = self.leName.text().strip()
        phone = self.lePhone.text().strip()
        if not name:
            QMessageBox.warning(self, "Validasi", "Nama supplier harus diisi")
            return
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QTableWidgetItem(str(row+1)))
        self.table.setItem(row, 1, QTableWidgetItem(name))
        self.table.setItem(row, 2, QTableWidgetItem(phone))
        self.leName.clear()
        self.lePhone.clear()

    def edit_supplier(self):
        sel = self.table.currentRow()
        if sel < 0:
            QMessageBox.information(self, "Info", "Pilih baris yang akan diubah")
            return
        name = self.leName.text().strip()
        phone = self.lePhone.text().strip()
        if not name:
            QMessageBox.warning(self, "Validasi", "Isi nama baru atau pilih data")
            return
        self.table.setItem(sel, 1, QTableWidgetItem(name))
        self.table.setItem(sel, 2, QTableWidgetItem(phone))

    def delete_supplier(self):
        sel = self.table.currentRow()
        if sel < 0:
            QMessageBox.information(self, "Info", "Pilih baris yang akan dihapus")
            return
        self.table.removeRow(sel)
