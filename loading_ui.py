
from PyQt6 import QtCore, QtGui, QtWidgets


class Ui_Laoding_Dialog(object):
    def setupUi(self, Laoding_Dialog):
        Laoding_Dialog.setObjectName("Laoding_Dialog")
        Laoding_Dialog.resize(400, 149)
        self.horizontalLayout = QtWidgets.QHBoxLayout(Laoding_Dialog)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.frame = QtWidgets.QFrame(parent=Laoding_Dialog)
        self.frame.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.frame.setObjectName("frame")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayout.setObjectName("verticalLayout")
        self.label = QtWidgets.QLabel(parent=self.frame)
        self.label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label.setObjectName("label")
        self.verticalLayout.addWidget(self.label)
        self.progressBar = QtWidgets.QProgressBar(parent=self.frame)
        self.progressBar.setProperty("value", 24)
        self.progressBar.setObjectName("progressBar")
        self.verticalLayout.addWidget(self.progressBar)
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.Hotel_Loaded_Label = QtWidgets.QLabel(parent=self.frame)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding, QtWidgets.QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.Hotel_Loaded_Label.sizePolicy().hasHeightForWidth())
        self.Hotel_Loaded_Label.setSizePolicy(sizePolicy)
        self.Hotel_Loaded_Label.setScaledContents(True)
        self.Hotel_Loaded_Label.setAlignment(QtCore.Qt.AlignmentFlag.AlignBottom|QtCore.Qt.AlignmentFlag.AlignLeading|QtCore.Qt.AlignmentFlag.AlignLeft)
        self.Hotel_Loaded_Label.setObjectName("Hotel_Loaded_Label")
        self.horizontalLayout_2.addWidget(self.Hotel_Loaded_Label)
        spacerItem = QtWidgets.QSpacerItem(148, 20, QtWidgets.QSizePolicy.Policy.Expanding, QtWidgets.QSizePolicy.Policy.Minimum)
        self.horizontalLayout_2.addItem(spacerItem)
        self.pushButton = QtWidgets.QPushButton(parent=self.frame)
        self.pushButton.setObjectName("pushButton")
        self.horizontalLayout_2.addWidget(self.pushButton)
        self.verticalLayout.addLayout(self.horizontalLayout_2)
        self.horizontalLayout.addWidget(self.frame)
        self.progressBar.setRange(0,0)
        self.pushButton.setDisabled(True)
        

        self.retranslateUi(Laoding_Dialog)
        QtCore.QMetaObject.connectSlotsByName(Laoding_Dialog)

    def retranslateUi(self, Laoding_Dialog):
        _translate = QtCore.QCoreApplication.translate
        Laoding_Dialog.setWindowTitle(_translate("Laoding_Dialog", "Dialog"))
        self.label.setText(_translate("Laoding_Dialog", " Please wait while we fetch available hotels... "))
        self.Hotel_Loaded_Label.setText(_translate("Laoding_Dialog", "Hotels loaded:"))
        self.pushButton.setText(_translate("Laoding_Dialog", "OK "))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Laoding_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec())