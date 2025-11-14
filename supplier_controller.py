# supplier_controller.py
import sys
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, Qt
from PySide6.QtWidgets import (QWidget, QApplication, QMessageBox,
                               QTableWidgetItem, QLineEdit, QTableWidget, QPushButton)
from crud_penjualan import CRUDPenjualan
import time

class SupplierForm(QWidget):
    def __init__(self, db: CRUDPenjualan, ui_path="supplier.ui"):
        super().__init__()
        self.db = db
        loader = QUiLoader()
        f = QFile(ui_path)
        if not f.exists():
            raise FileNotFoundError(f"UI file '{ui_path}' tidak ditemukan.")
        f.open(QFile.ReadOnly)
        self.ui = loader.load(f, None)
        f.close()
        if self.ui is None:
            raise RuntimeError("Gagal memuat UI.")

        # Jika Anda ingin menampilkan window ini secara langsung:
        self.ui.setParent(self)
        self.setWindowTitle("Form Supplier")
        self.resize(self.ui.width(), self.ui.height())

        # Cari widget di .ui (sesuaikan nama objek di Qt Designer)
        # Saya mencoba nama umum; jika beda, ubah sesuai objectName di .ui Anda.
        self.editId = self._find_widget(['editIdSupplier', 'lineEditId', 'editIDSupplier'], QLineEdit)
        self.editNama = self._find_widget(['editNamaSupplier', 'lineEditNama', 'editNama'], QLineEdit)
        self.editAlamat = self._find_widget(['editAlamatSupplier', 'lineEditAlamat', 'editAlamat'], QLineEdit)
        self.editNoTelp = self._find_widget(['editNoTelp', 'lineEditNoTelp', 'editTelepon'], QLineEdit)
        self.editNamaBarang = self._find_widget(['editNamaBarangSupply', 'lineEditNamaBarang', 'editNamaBarang'], QLineEdit)
        self.editKodeProduk = self._find_widget(['editKodeProduk', 'lineEditKodeProduk', 'editKodeProdukSupplier'], QLineEdit)

        self.btnSave = self._find_widget(['btnSaveSupplier', 'pushButtonSave', 'btnSave'], QPushButton)
        self.btnEdit = self._find_widget(['btnEditSupplier', 'pushButtonEdit', 'btnEdit'], QPushButton)
        self.btnDelete = self._find_widget(['btnDeleteSupplier', 'pushButtonDelete', 'btnDelete'], QPushButton)
        self.table = self._find_widget(['tableSupplier', 'tableWidgetSupplier', 'table'], QTableWidget)

        # Sambungkan sinyal
        if self.btnSave: self.btnSave.clicked.connect(self.save_supplier)
        if self.btnEdit: self.btnEdit.clicked.connect(self.edit_supplier)
        if self.btnDelete: self.btnDelete.clicked.connect(self.delete_supplier)
        if self.table:
            self.table.itemSelectionChanged.connect(self.on_table_select)

        # Muat data awal
        self.load_table()

    def _find_widget(self, names, klass):
        for name in names:
            w = self.ui.findChild(klass, name)
            if w:
                return w
        return None

    def load_table(self):
        if not self.table:
            return
        rows = self.db.dataSupplier()
        self.table.setRowCount(0)
        # set column headers kalau belum di-set di .ui
        headers = ["ID", "Nama", "Alamat", "No Telp", "Nama Barang", "Kode Produk"]
        if self.table.columnCount() < len(headers):
            self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)
        for r_idx, row in enumerate(rows):
            self.table.insertRow(r_idx)
            self.table.setItem(r_idx, 0, QTableWidgetItem(row.get('id_supplier') or ""))
            self.table.setItem(r_idx, 1, QTableWidgetItem(row.get('nama_supplier') or ""))
            self.table.setItem(r_idx, 2, QTableWidgetItem(row.get('alamat_supplier') or ""))
            self.table.setItem(r_idx, 3, QTableWidgetItem(row.get('no_telp') or ""))
            self.table.setItem(r_idx, 4, QTableWidgetItem(row.get('nama_barang_supply') or ""))
            self.table.setItem(r_idx, 5, QTableWidgetItem(row.get('kode_produk') or ""))

        self.table.resizeColumnsToContents()

    def generate_id(self):
        # ID sederhana: SUP + timestamp (ubah sesuai kebutuhan)
        return f"SUP{int(time.time())}"

    def save_supplier(self):
        id_supplier = (self.editId.text().strip() if self.editId else "").strip()
        if not id_supplier:
            id_supplier = self.generate_id()
            if self.editId:
                self.editId.setText(id_supplier)

        nama = (self.editNama.text() if self.editNama else "")
        alamat = (self.editAlamat.text() if self.editAlamat else "")
        no_telp = (self.editNoTelp.text() if self.editNoTelp else "")
        nama_barang = (self.editNamaBarang.text() if self.editNamaBarang else "")
        kode_produk = (self.editKodeProduk.text() if self.editKodeProduk else "")

        try:
            self.db.simpanSupplier(id_supplier, nama, alamat, no_telp, nama_barang, kode_produk)
            QMessageBox.information(self, "Sukses", "Data supplier berhasil disimpan.")
            self.load_table()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal simpan: {e}")

    def edit_supplier(self):
        if not self.table:
            return
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih baris yang akan diubah.")
            return
        id_supplier = self.table.item(row, 0).text()
        # ambil nilai dari form (user harus mengisi atau Anda bisa isi otomatis dari select)
        nama = (self.editNama.text() if self.editNama else "")
        alamat = (self.editAlamat.text() if self.editAlamat else "")
        no_telp = (self.editNoTelp.text() if self.editNoTelp else "")
        nama_barang = (self.editNamaBarang.text() if self.editNamaBarang else "")
        kode_produk = (self.editKodeProduk.text() if self.editKodeProduk else "")

        try:
            self.db.ubahSupplier(id_supplier, nama, alamat, no_telp, nama_barang, kode_produk)
            QMessageBox.information(self, "Sukses", "Data supplier berhasil diperbarui.")
            self.load_table()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal ubah: {e}")

    def delete_supplier(self):
        if not self.table:
            return
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih baris yang akan dihapus.")
            return
        id_supplier = self.table.item(row, 0).text()
        confirm = QMessageBox.question(self, "Konfirmasi", f"Hapus supplier dengan ID {id_supplier} ?",
                                       QMessageBox.Yes | QMessageBox.No)
        if confirm == QMessageBox.Yes:
            try:
                self.db.hapusSupplier(id_supplier)
                QMessageBox.information(self, "Sukses", "Data supplier berhasil dihapus.")
                self.load_table()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Gagal hapus: {e}")

    def on_table_select(self):
        # Isi form ketika baris dipilih
        row = self.table.currentRow()
        if row < 0:
            return
        try:
            if self.editId:
                self.editId.setText(self.table.item(row, 0).text())
            if self.editNama:
                self.editNama.setText(self.table.item(row, 1).text())
            if self.editAlamat:
                self.editAlamat.setText(self.table.item(row, 2).text())
            if self.editNoTelp:
                self.editNoTelp.setText(self.table.item(row, 3).text())
            if self.editNamaBarang:
                self.editNamaBarang.setText(self.table.item(row, 4).text())
            if self.editKodeProduk:
                self.editKodeProduk.setText(self.table.item(row, 5).text())
        except Exception:
            # jika ada item kosong atau index error, abaikan
            pass

if __name__ == "__main__":
    # Contoh menjalankan form secara langsung
    app = QApplication(sys.argv)
    # Sesuaikan kredensial jika perlu:
    db = CRUDPenjualan(host='localhost', user='root', password='', database='penjualan')
    form = SupplierForm(db=db, ui_path="supplier.ui")
    form.show()
    ret = app.exec()
    db.close()
    sys.exit(ret)
