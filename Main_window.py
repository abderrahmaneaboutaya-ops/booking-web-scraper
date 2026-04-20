
from PyQt6 import QtCore, QtGui, QtWidgets
from PyQt6.QtWidgets import QLineEdit,QDialog,QHeaderView,QFileDialog
from PyQt6.QtCore import pyqtSignal,QThread,QObject,QAbstractTableModel,Qt
from The_Work import Worker
from loading_ui import Ui_Laoding_Dialog
from My_Calander import Ui_Dialog
from loading_ui import Ui_Laoding_Dialog




class Ui_MainWindow(QObject):
    glob = pyqtSignal(str,str,str)
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(829, 605)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        font = QtGui.QFont()
        font.setFamily("Maiandra GD")
        MainWindow.setFont(font)
        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout(self.centralwidget)
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        spacerItem = QtWidgets.QSpacerItem(17, 28, QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Fixed)
        self.verticalLayout_4.addItem(spacerItem)
        self.Note_Label = QtWidgets.QLabel(parent=self.centralwidget)
        self.Note_Label.setScaledContents(False)
        self.Note_Label.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.Note_Label.setWordWrap(True)
        self.Note_Label.setObjectName("Note_Label")
        self.verticalLayout_4.addWidget(self.Note_Label)
        spacerItem1 = QtWidgets.QSpacerItem(17, 28, QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Fixed)
        self.verticalLayout_4.addItem(spacerItem1)
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.splitter = QtWidgets.QSplitter(parent=self.centralwidget)
        self.splitter.setOrientation(QtCore.Qt.Orientation.Horizontal)
        self.splitter.setObjectName("splitter")
        self.widget = QtWidgets.QWidget(parent=self.splitter)
        self.widget.setObjectName("widget")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.widget)
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.icon1 = QtWidgets.QLabel(parent=self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.icon1.sizePolicy().hasHeightForWidth())
        self.icon1.setSizePolicy(sizePolicy)
        self.icon1.setText("")
        self.icon1.setPixmap(QtGui.QPixmap("07_Calendar_47149.png"))
        self.icon1.setScaledContents(True)
        self.icon1.setObjectName("icon1")
        self.verticalLayout_2.addWidget(self.icon1)
        self.icon2 = QtWidgets.QLabel(parent=self.widget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.icon2.sizePolicy().hasHeightForWidth())
        self.icon2.setSizePolicy(sizePolicy)
        self.icon2.setText("")
        self.icon2.setPixmap(QtGui.QPixmap("airplane_fly_travel_icon-icons.com_51074.png"))
        self.icon2.setScaledContents(True)
        self.icon2.setObjectName("icon2")
        self.verticalLayout_2.addWidget(self.icon2)
        self.widget1 = QtWidgets.QWidget(parent=self.splitter)
        self.widget1.setObjectName("widget1")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.widget1)
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.Location_input=self.My_input(parent=self.widget1)
        self.Location_input.setEnabled(True)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Expanding, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.Location_input.sizePolicy().hasHeightForWidth())
        self.Location_input.setSizePolicy(sizePolicy)
        self.Location_input.setAlignment(QtCore.Qt.AlignmentFlag.AlignLeading|QtCore.Qt.AlignmentFlag.AlignLeft|QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.Location_input.setCursorMoveStyle(QtCore.Qt.CursorMoveStyle.LogicalMoveStyle)
        self.Location_input.setClearButtonEnabled(True)
        self.Location_input.setObjectName("Location_input")
        self.verticalLayout_3.addWidget(self.Location_input)
        self.Calander_BTN = QtWidgets.QPushButton(parent=self.widget1)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.Calander_BTN.sizePolicy().hasHeightForWidth())
        self.Calander_BTN.setSizePolicy(sizePolicy)
        self.Calander_BTN.setCheckable(False)
        self.Calander_BTN.setAutoRepeat(False)
        self.Calander_BTN.setFlat(False)
        self.Calander_BTN.setObjectName("Calander_BTN")
        self.verticalLayout_3.addWidget(self.Calander_BTN)
        self.horizontalLayout_2.addWidget(self.splitter)
        spacerItem2 = QtWidgets.QSpacerItem(225, 61, QtWidgets.QSizePolicy.Policy.Expanding, QtWidgets.QSizePolicy.Policy.Minimum)
        self.horizontalLayout_2.addItem(spacerItem2)
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setObjectName("verticalLayout")
        spacerItem3 = QtWidgets.QSpacerItem(17, 13, QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Fixed)
        self.verticalLayout.addItem(spacerItem3)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.label_4 = QtWidgets.QLabel(parent=self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_4.sizePolicy().hasHeightForWidth())
        self.label_4.setSizePolicy(sizePolicy)
        self.label_4.setText("")
        self.label_4.setPixmap(QtGui.QPixmap("036hotel_113717.png"))
        self.label_4.setScaledContents(True)
        self.label_4.setObjectName("label_4")
        self.horizontalLayout.addWidget(self.label_4)
        self.Scraping_BTN = QtWidgets.QPushButton(parent=self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(13)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.Scraping_BTN.sizePolicy().hasHeightForWidth())
        self.Scraping_BTN.setSizePolicy(sizePolicy)
        self.Scraping_BTN.setObjectName("Scraping_BTN")
        self.horizontalLayout.addWidget(self.Scraping_BTN)
        self.verticalLayout.addLayout(self.horizontalLayout)
        spacerItem4 = QtWidgets.QSpacerItem(17, 13, QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Fixed)
        self.verticalLayout.addItem(spacerItem4)
        self.horizontalLayout_2.addLayout(self.verticalLayout)
        self.horizontalLayout_5.addLayout(self.horizontalLayout_2)
        spacerItem5 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Minimum)
        self.horizontalLayout_5.addItem(spacerItem5)
        self.verticalLayout_4.addLayout(self.horizontalLayout_5)
        self.Selection_Label = QtWidgets.QLabel(parent=self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.Selection_Label.sizePolicy().hasHeightForWidth())
        self.Selection_Label.setSizePolicy(sizePolicy)
        self.Selection_Label.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.Selection_Label.setFrameShadow(QtWidgets.QFrame.Shadow.Sunken)
        self.Selection_Label.setLineWidth(3)
        self.Selection_Label.setObjectName("Selection_Label")
        self.verticalLayout_4.addWidget(self.Selection_Label)
        spacerItem6 = QtWidgets.QSpacerItem(17, 88, QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Fixed)
        self.verticalLayout_4.addItem(spacerItem6)
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.note2 = QtWidgets.QLabel(parent=self.centralwidget)
        self.note2.setLineWidth(8)
        self.note2.setTextFormat(QtCore.Qt.TextFormat.PlainText)
        self.note2.setScaledContents(False)
        self.note2.setAlignment(QtCore.Qt.AlignmentFlag.AlignLeading|QtCore.Qt.AlignmentFlag.AlignLeft|QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.note2.setObjectName("note2")
        self.horizontalLayout_4.addWidget(self.note2)
        spacerItem7 = QtWidgets.QSpacerItem(548, 20, QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Minimum)
        self.horizontalLayout_4.addItem(spacerItem7)
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.icon4 = QtWidgets.QLabel(parent=self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.icon4.sizePolicy().hasHeightForWidth())
        self.icon4.setSizePolicy(sizePolicy)
        self.icon4.setText("")
        self.icon4.setPixmap(QtGui.QPixmap("H.png"))
        self.icon4.setScaledContents(True)
        self.icon4.setObjectName("icon4")
        self.horizontalLayout_3.addWidget(self.icon4)
        self.Export_BTN = QtWidgets.QPushButton(parent=self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Policy.Fixed, QtWidgets.QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.Export_BTN.sizePolicy().hasHeightForWidth())
        self.Export_BTN.setSizePolicy(sizePolicy)
        self.Export_BTN.setObjectName("Export_BTN")
        self.horizontalLayout_3.addWidget(self.Export_BTN)
        self.horizontalLayout_4.addLayout(self.horizontalLayout_3)
        self.verticalLayout_4.addLayout(self.horizontalLayout_4)
        self.Results_Table = QtWidgets.QTableView(parent=self.centralwidget)
        self.Results_Table.setObjectName("Results_Table")
        self.Results_Table.setWordWrap(True)

        header = self.Results_Table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)

        self.Results_Table.resizeRowsToContents()# (اختياري) تحسين العرض
        self.Results_Table.setAlternatingRowColors(True)
        self.Results_Table.setSortingEnabled(True)

        self.verticalLayout_4.addWidget(self.Results_Table)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 829, 33))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.Calander_BTN.setDisabled(True)
        self.Location_input.no_input.connect(lambda:self.Calander_BTN.setDisabled(True))
        self.Location_input.has_input.connect(lambda:self.Calander_BTN.setDisabled(False))
        self.Scraping_BTN.clicked.connect(self.start_scraping)


        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
        MainWindow.setTabOrder(self.Location_input, self.Calander_BTN)
        MainWindow.setTabOrder(self.Calander_BTN, self.Scraping_BTN)
        MainWindow.setTabOrder(self.Scraping_BTN, self.Results_Table)
        MainWindow.setTabOrder(self.Results_Table, self.Export_BTN)

        self.Calander_Diolog=QDialog()
        self.uic=Ui_Dialog()
        self.uic.setupUi(self.Calander_Diolog)

        self.Laoding_Dialog=QDialog()
        self.uil=Ui_Laoding_Dialog()
        self.uil.setupUi(self.Laoding_Dialog)

        self.Scraping_BTN.setDisabled(True)
        self.uic.pushButton.clicked.connect(lambda:ui.Scraping_BTN.setDisabled(False))
        self.Scraping_BTN.clicked.connect(lambda:ui.Scraping_BTN.setDisabled(True))
        self.Calander_BTN.clicked.connect(self.Calander_Diolog.show)
        self.uic.extr.connect(ui.handle_dates_ui)
        self.uic.extr.connect(self.uic.Get_Data)
        self.Scraping_BTN.clicked.connect(self.Laoding_Dialog.show)
        self.Export_BTN.clicked.connect(self.save_data)
        

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.Note_Label.setText(_translate("MainWindow", "\"This application uses web scraping to collect hotel data from Booking.com for educational and research purposes only.\""))
        self.Location_input.setPlaceholderText(_translate("MainWindow", "Enter the location you want to search in"))
        self.Calander_BTN.setText(_translate("MainWindow", "Click Here To Select Stay Dates               "))
        self.Scraping_BTN.setText(_translate("MainWindow", "Get Hotels from booking.com     "))
        self.Selection_Label.setText(_translate("MainWindow", "Your selection:"))
        self.note2.setText(_translate("MainWindow", "Results:"))
        self.Export_BTN.setText(_translate("MainWindow", "Export CSV"))

    def handle_dates_ui(self, date1,date2):
            self.Selection_Label.setText(f"Selection: Check-in: {date1}  |  Check-out: {date2} ")
            self.Location=self.Location_input.text()
            self.check_in=date1
            self.check_out=date2
            self.glob.emit(self.Location,self.check_in,self.check_out)

    def handle_result(self,Hotels_loaded):
         self.uil.Hotel_Loaded_Label.setText(Hotels_loaded)

    def loading_is_done(self):
         self.uil.label.setText("It's Done")
         self.uil.progressBar.hide()
         self.uil.pushButton.setDisabled(False)
        
    
    def start_scraping(self):
              self.thread = QThread()
              self.worker=Worker(self.Location,self.check_in,self.check_out)
              self.thread.start()
              self.worker.moveToThread(self.thread)
              self.thread.started.connect(self.worker.run)
              self.worker.finished.connect(self.thread.quit)
              self.worker.finished.connect(self.worker.deleteLater)
              self.thread.finished.connect(self.thread.deleteLater)
              self.worker.loaded.connect(self.handle_result)
              self.worker.finished.connect(self.loading_is_done)
              self.uil.pushButton.clicked.connect(self.Laoding_Dialog.close)
              self.worker.send_data.connect(self.display_result)

    def display_result(self,data):
                 self.model=self.TableModel(data)
                 self.Results_Table.setModel(self.model)

    def save_data(self):
        file_path, _ = QFileDialog.getSaveFileName(
            None,
            "Save File",
            "",
            "Excel Files (*.xlsx);;CSV Files (*.csv)"
        )

        if file_path:
            if file_path.endswith(".csv"):
                self.worker.df.to_csv(file_path, index=False)
            else:
                if not file_path.endswith(".xlsx"):
                    file_path += ".xlsx"
                self.worker.df.to_excel(file_path, index=False)

            print("File saved:", file_path)


              
              

              

    class My_input(QLineEdit):
       no_input = pyqtSignal()
       has_input = pyqtSignal()

       def __init__(self, parent=None):
           super().__init__(parent)
           self.textChanged.connect(self.checking)

       def checking(self):
            if self.text().strip() == "":
               self.no_input.emit()
            else:
               self.has_input.emit()
    
    class TableModel(QAbstractTableModel):
        def __init__(self, data):
            super().__init__()
            self._data = data

        def rowCount(self, parent=None):
              return self._data.shape[0]

        def columnCount(self, parent=None):
              return self._data.shape[1]

        def data(self, index, role):
             if role == Qt.ItemDataRole.DisplayRole:
                 value = self._data.iloc[index.row(), index.column()]
                 return str(value)

        def headerData(self, section, orientation, role):
              if role == Qt.ItemDataRole.DisplayRole:
                  if orientation == Qt.Orientation.Horizontal:
                      return str(self._data.columns[section])
                  if orientation == Qt.Orientation.Vertical:
                    return str(self._data.index[section])
                  
      
              
    

      
        

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())




           