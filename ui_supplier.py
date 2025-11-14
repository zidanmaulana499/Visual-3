# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'supplier.ui'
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

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(526, 414)
        self.label = QLabel(Form)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(160, 10, 101, 16))
        font = QFont()
        font.setFamilies([u"Poppins"])
        font.setBold(True)
        self.label.setFont(font)
        self.editNamaSupplier = QLineEdit(Form)
        self.editNamaSupplier.setObjectName(u"editNamaSupplier")
        self.editNamaSupplier.setGeometry(QRect(140, 90, 331, 20))
        self.label_2 = QLabel(Form)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(50, 90, 71, 16))
        self.label_3 = QLabel(Form)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(50, 120, 61, 16))
        self.label_4 = QLabel(Form)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(50, 150, 51, 16))
        self.editTelpon = QLineEdit(Form)
        self.editTelpon.setObjectName(u"editTelpon")
        self.editTelpon.setGeometry(QRect(140, 120, 331, 20))
        self.editAlamat = QLineEdit(Form)
        self.editAlamat.setObjectName(u"editAlamat")
        self.editAlamat.setGeometry(QRect(140, 150, 331, 20))
        self.btnSaveSupplier = QPushButton(Form)
        self.btnSaveSupplier.setObjectName(u"btnSaveSupplier")
        self.btnSaveSupplier.setGeometry(QRect(50, 200, 56, 18))
        self.btnEditSupplier = QPushButton(Form)
        self.btnEditSupplier.setObjectName(u"btnEditSupplier")
        self.btnEditSupplier.setGeometry(QRect(160, 200, 56, 18))
        self.btnHapusSupplier = QPushButton(Form)
        self.btnHapusSupplier.setObjectName(u"btnHapusSupplier")
        self.btnHapusSupplier.setGeometry(QRect(250, 200, 56, 18))
        self.tableWidget = QTableWidget(Form)
        if (self.tableWidget.columnCount() < 4):
            self.tableWidget.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(50, 230, 421, 192))
        self.label_5 = QLabel(Form)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(50, 60, 81, 16))
        self.editIdSupplier = QLineEdit(Form)
        self.editIdSupplier.setObjectName(u"editIdSupplier")
        self.editIdSupplier.setGeometry(QRect(140, 60, 331, 20))

        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"FORM SUPPLIER", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Nama Supplier", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"No.Telpon", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Alamat", None))
        self.btnSaveSupplier.setText(QCoreApplication.translate("Form", u"Simpan", None))
        self.btnEditSupplier.setText(QCoreApplication.translate("Form", u"Edit", None))
        self.btnHapusSupplier.setText(QCoreApplication.translate("Form", u"Hapus", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Form", u"Id Supplier", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Form", u"Nama Supplier", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Form", u"Kontak Supplier", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("Form", u"Alamat Supplier", None));
        self.label_5.setText(QCoreApplication.translate("Form", u"Id Supplier", None))
    # retranslateUi

