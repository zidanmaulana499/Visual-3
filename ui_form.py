# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QMainWindow, QMenu, QMenuBar,
    QSizePolicy, QStatusBar, QWidget)

class Ui_Main(object):
    def setupUi(self, Main):
        if not Main.objectName():
            Main.setObjectName(u"Main")
        Main.resize(800, 600)
        self.actionSupplier = QAction(Main)
        self.actionSupplier.setObjectName(u"actionSupplier")
        self.actionProduk = QAction(Main)
        self.actionProduk.setObjectName(u"actionProduk")
        self.actionTransaksi = QAction(Main)
        self.actionTransaksi.setObjectName(u"actionTransaksi")
        self.actionPelanggan = QAction(Main)
        self.actionPelanggan.setObjectName(u"actionPelanggan")
        self.centralwidget = QWidget(Main)
        self.centralwidget.setObjectName(u"centralwidget")
        Main.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Main)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 18))
        self.menuHalaman_Utama = QMenu(self.menubar)
        self.menuHalaman_Utama.setObjectName(u"menuHalaman_Utama")
        Main.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Main)
        self.statusbar.setObjectName(u"statusbar")
        Main.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuHalaman_Utama.menuAction())
        self.menuHalaman_Utama.addAction(self.actionSupplier)
        self.menuHalaman_Utama.addAction(self.actionProduk)
        self.menuHalaman_Utama.addAction(self.actionTransaksi)
        self.menuHalaman_Utama.addAction(self.actionPelanggan)

        self.retranslateUi(Main)

        QMetaObject.connectSlotsByName(Main)
    # setupUi

    def retranslateUi(self, Main):
        Main.setWindowTitle(QCoreApplication.translate("Main", u"Main", None))
        self.actionSupplier.setText(QCoreApplication.translate("Main", u"Supplier", None))
        self.actionProduk.setText(QCoreApplication.translate("Main", u"Produk", None))
        self.actionTransaksi.setText(QCoreApplication.translate("Main", u"Transaksi", None))
        self.actionPelanggan.setText(QCoreApplication.translate("Main", u"Pelanggan", None))
        self.menuHalaman_Utama.setTitle(QCoreApplication.translate("Main", u"Halaman Utama", None))
    # retranslateUi

