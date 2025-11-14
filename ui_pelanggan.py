# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pelanggan.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QWidget)

class Ui_PelangganForm(object):
    def setupUi(self, PelangganForm):
        if not PelangganForm.objectName():
            PelangganForm.setObjectName(u"PelangganForm")
        PelangganForm.resize(400, 300)
        self.btnSimpan = QPushButton(PelangganForm)
        self.btnSimpan.setObjectName(u"btnSimpan")
        self.btnSimpan.setGeometry(QRect(60, 160, 56, 18))
        self.btnEdit = QPushButton(PelangganForm)
        self.btnEdit.setObjectName(u"btnEdit")
        self.btnEdit.setGeometry(QRect(140, 160, 56, 18))
        self.btnHapus = QPushButton(PelangganForm)
        self.btnHapus.setObjectName(u"btnHapus")
        self.btnHapus.setGeometry(QRect(230, 160, 56, 18))
        self.label = QLabel(PelangganForm)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(60, 40, 71, 16))
        self.label_2 = QLabel(PelangganForm)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(60, 80, 37, 12))
        self.label_3 = QLabel(PelangganForm)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(60, 120, 61, 16))
        self.editKode = QLineEdit(PelangganForm)
        self.editKode.setObjectName(u"editKode")
        self.editKode.setGeometry(QRect(140, 40, 231, 20))
        self.editNama = QLineEdit(PelangganForm)
        self.editNama.setObjectName(u"editNama")
        self.editNama.setGeometry(QRect(140, 80, 231, 20))
        self.editAlamat = QLineEdit(PelangganForm)
        self.editAlamat.setObjectName(u"editAlamat")
        self.editAlamat.setGeometry(QRect(140, 120, 231, 20))
        self.tableWidget = QTableWidget(PelangganForm)
        if (self.tableWidget.columnCount() < 3):
            self.tableWidget.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(60, 190, 311, 192))

        self.retranslateUi(PelangganForm)

        QMetaObject.connectSlotsByName(PelangganForm)
    # setupUi

    def retranslateUi(self, PelangganForm):
        PelangganForm.setWindowTitle(QCoreApplication.translate("PelangganForm", u"Form", None))
        self.btnSimpan.setText(QCoreApplication.translate("PelangganForm", u"Simpan", None))
        self.btnEdit.setText(QCoreApplication.translate("PelangganForm", u"Edit", None))
        self.btnHapus.setText(QCoreApplication.translate("PelangganForm", u"Hapus", None))
        self.label.setText(QCoreApplication.translate("PelangganForm", u"Kode Pelanggan", None))
        self.label_2.setText(QCoreApplication.translate("PelangganForm", u"Nama", None))
        self.label_3.setText(QCoreApplication.translate("PelangganForm", u"Alamat", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("PelangganForm", u"Kode Pelanggan", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("PelangganForm", u"Nama", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("PelangganForm", u"ALamat", None));
    # retranslateUi

