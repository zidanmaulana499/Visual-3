# pelanggan.py
import importlib
import inspect
from PySide6.QtWidgets import (
    QWidget, QMainWindow, QMessageBox,
    QLineEdit, QTextEdit, QTableWidget, QTableWidgetItem, QPushButton
)
from PySide6.QtCore import Qt

# coba import modul ui_pelanggan yang dihasilkan oleh pyside6-uic
Ui_Pelanggan_Class = None
try:
    ui_mod = importlib.import_module("ui_pelanggan")
    for name in dir(ui_mod):
        if name.startswith("Ui_"):
            candidate = getattr(ui_mod, name)
            if inspect.isclass(candidate):
                Ui_Pelanggan_Class = candidate
                break
except Exception:
    Ui_Pelanggan_Class = None

if Ui_Pelanggan_Class is None:
    raise ImportError(
        "Gagal mengimpor kelas UI dari ui_pelanggan.py. "
        "Pastikan Anda menjalankan:\n"
        "    pyside6-uic pelanggan.ui -o ui_pelanggan.py\n"
        "dan file tersebut berada di folder yang sama dengan pelanggan.py, "
        "dan berisi kelas yang namanya diawali 'Ui_'."
    )

class PelangganWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._is_mainwindow = False
        self._window = None
        self.ui = Ui_Pelanggan_Class()

        if "MainWindow" in Ui_Pelanggan_Class.__name__:
            self._is_mainwindow = True
            self._window = QMainWindow(parent)
            self.ui.setupUi(self._window)
            self.container = self._window
        else:
            self.ui.setupUi(self)
            self.container = self

        # cari widget-button dan table sesuai nama yang Anda sebutkan (btnSimpan, btnEdit, btnHapus, tableWidget)
        self.btnSimpan = getattr(self.ui, "btnSimpan", None) or self.container.findChild(QPushButton, "btnSimpan")
        self.btnEdit = getattr(self.ui, "btnEdit", None) or self.container.findChild(QPushButton, "btnEdit")
        self.btnHapus = getattr(self.ui, "btnHapus", None) or self.container.findChild(QPushButton, "btnHapus")
        self.tableWidget = getattr(self.ui, "tableWidget", None) or self.container.findChild(QTableWidget, "tableWidget")

        # helper untuk mencari field Kode / Nama / Alamat dengan beberapa kemungkinan nama
        def find_lineedit_by_keys(keys):
            # coba atribut pada ui dulu
            for k in keys:
                w = getattr(self.ui, k, None)
                if isinstance(w, QLineEdit):
                    return w
                if isinstance(w, QTextEdit):
                    return w
            # lalu findChild pada container
            for k in keys:
                w = self.container.findChild(QLineEdit, k)
                if w: return w
                w2 = self.container.findChild(QTextEdit, k)
                if w2: return w2
            # coba semua QLineEdit / QTextEdit dan pilih yang nama objek mengandung k
            for child in self.container.findChildren(QLineEdit):
                name = child.objectName().lower()
                for k in keys:
                    if k.lower() in name:
                        return child
            for child in self.container.findChildren(QTextEdit):
                name = child.objectName().lower()
                for k in keys:
                    if k.lower() in name:
                        return child
            # fallback: ambil QLineEdit pertama
            le = self.container.findChildren(QLineEdit)
            if le: return le[0]
            te = self.container.findChildren(QTextEdit)
            if te: return te[0]
            return None

        # daftar nama kemungkinan untuk tiap field
        self.kode_widget = find_lineedit_by_keys(["kode", "kodePelanggan", "kode_pelanggan", "lineEditKode", "leKode", "txtKode"])
        self.nama_widget = find_lineedit_by_keys(["nama", "lineEditNama", "leNama", "txtNama"])
        # alamat mungkin QLineEdit atau QTextEdit
        self.alamat_widget = find_lineedit_by_keys(["alamat", "textEditAlamat", "teAlamat", "lineEditAlamat", "txtAlamat"])

        # validasi minimal widget penting ada
        if any(w is None for w in (self.btnSimpan, self.btnEdit, self.btnHapus, self.tableWidget)):
            raise RuntimeError("Tidak menemukan salah satu widget penting: btnSimpan, btnEdit, btnHapus, atau tableWidget. "
                               "Pastikan objectName di .ui sesuai dan file ui_pelanggan.py adalah hasil uic yang benar.")

        # setup table (pastikan 3 kolom: Kode, Nama, Alamat)
        self.tableWidget.setColumnCount(3)
        self.tableWidget.setHorizontalHeaderLabels(["Kode", "Nama", "Alamat"])
        self.tableWidget.horizontalHeader().setStretchLastSection(True)

        # status untuk edit
        self.editing_row = None

        # koneksi sinyal
        self.btnSimpan.clicked.connect(self.on_simpan)
        self.btnEdit.clicked.connect(self.on_edit)
        self.btnHapus.clicked.connect(self.on_hapus)
        self.tableWidget.itemSelectionChanged.connect(self.on_table_selection_changed)

    # util untuk baca field (mendukung QLineEdit atau QTextEdit)
    def _get_text(self, widget):
        if widget is None:
            return ""
        if isinstance(widget, QTextEdit):
            return widget.toPlainText().strip()
        if isinstance(widget, QLineEdit):
            return widget.text().strip()
        # generic fallback
        try:
            return widget.text().strip()
        except Exception:
            return ""

    def _set_text(self, widget, text):
        if widget is None:
            return
        if isinstance(widget, QTextEdit):
            widget.setPlainText(text)
        elif isinstance(widget, QLineEdit):
            widget.setText(text)
        else:
            try:
                widget.setText(text)
            except Exception:
                pass

    def clear_inputs(self):
        self._set_text(self.kode_widget, "")
        self._set_text(self.nama_widget, "")
        self._set_text(self.alamat_widget, "")
        self.editing_row = None
        # clear selection di table
        self.tableWidget.clearSelection()

    def on_simpan(self):
        kode = self._get_text(self.kode_widget)
        nama = self._get_text(self.nama_widget)
        alamat = self._get_text(self.alamat_widget)

        if not kode:
            QMessageBox.warning(self.container, "Peringatan", "Kode pelanggan harus diisi.")
            return
        if not nama:
            QMessageBox.warning(self.container, "Peringatan", "Nama harus diisi.")
            return

        # jika sedang mengedit baris tertentu -> update
        if self.editing_row is not None:
            row = self.editing_row
            self.tableWidget.setItem(row, 0, QTableWidgetItem(kode))
            self.tableWidget.setItem(row, 1, QTableWidgetItem(nama))
            self.tableWidget.setItem(row, 2, QTableWidgetItem(alamat))
            QMessageBox.information(self.container, "Sukses", "Data berhasil diperbarui.")
            self.clear_inputs()
            return

        # cek duplikat kode
        for r in range(self.tableWidget.rowCount()):
            item = self.tableWidget.item(r, 0)
            if item and item.text() == kode:
                QMessageBox.warning(self.container, "Duplikat", "Kode pelanggan sudah ada. Gunakan Edit untuk mengubah.")
                return

        # tambah baris baru
        row_pos = self.tableWidget.rowCount()
        self.tableWidget.insertRow(row_pos)
        self.tableWidget.setItem(row_pos, 0, QTableWidgetItem(kode))
        self.tableWidget.setItem(row_pos, 1, QTableWidgetItem(nama))
        self.tableWidget.setItem(row_pos, 2, QTableWidgetItem(alamat))
        QMessageBox.information(self.container, "Sukses", "Data berhasil disimpan.")
        self.clear_inputs()

    def on_edit(self):
        sel = self.tableWidget.selectedItems()
        if not sel:
            QMessageBox.warning(self.container, "Peringatan", "Pilih baris yang ingin di-edit terlebih dahulu.")
            return
        # ambil baris dari item pertama yang dipilih
        row = sel[0].row()
        self.editing_row = row
        kode = self.tableWidget.item(row, 0).text() if self.tableWidget.item(row, 0) else ""
        nama = self.tableWidget.item(row, 1).text() if self.tableWidget.item(row, 1) else ""
        alamat = self.tableWidget.item(row, 2).text() if self.tableWidget.item(row, 2) else ""
        self._set_text(self.kode_widget, kode)
        self._set_text(self.nama_widget, nama)
        self._set_text(self.alamat_widget, alamat)

    def on_hapus(self):
        sel = self.tableWidget.selectedItems()
        if not sel:
            QMessageBox.warning(self.container, "Peringatan", "Pilih baris yang ingin dihapus terlebih dahulu.")
            return
        row = sel[0].row()
        kode = self.tableWidget.item(row, 0).text() if self.tableWidget.item(row, 0) else ""
        confirm = QMessageBox.question(
            self.container, "Konfirmasi",
            f"Yakin ingin menghapus data dengan kode '{kode}'?",
            QMessageBox.Yes | QMessageBox.No
        )
        if confirm == QMessageBox.Yes:
            self.tableWidget.removeRow(row)
            QMessageBox.information(self.container, "Sukses", "Data berhasil dihapus.")
            self.clear_inputs()

    def on_table_selection_changed(self):
        # saat pilih baris, nonaktifkan editing_row (harus tekan Edit agar mengisi form)
        self.editing_row = None

    def show(self):
        if self._is_mainwindow and self._window is not None:
            self._window.show()
        else:
            super().show()

    def close(self):
        if self._is_mainwindow and self._window is not None:
            self._window.close()
        else:
            super().close()
