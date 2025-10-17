#connect libraries
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget,  QPushButton, QHBoxLayout, QVBoxLayout, QLabel, QMessageBox, QRadioButton
#create app and window
def show_win():
    victory_win = QMessageBox()
    victory_win.setText("[WINNER PLACEHOLDER] \n [REMOVE BEFORE SHOW]")
    victory_win.exec_()

def show_lose():
    victory_lose = QMessageBox()
    victory_lose.setText("[LOSER PLACEHOLDER] \n [REMOVE BEFORE START]")
    victory_lose.exec_()

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle("[WINDOW PLACEHOLDER] --- [REMOVE BEFORE START]")
main_win.resize(400,200)


#create the widgets of the main window
question = QLabel("When was the Mac OS X 10.0 Cheetah made?")
answer1 = QRadioButton("2016")
answer2 = QRadioButton("2021")
answer3 = QRadioButton("1997")
answer4 = QRadioButton("2001")
#locate the widgets according to the layouts
layout_main = QVBoxLayout()
layoutH1 = QHBoxLayout()
layoutH2 = QHBoxLayout()
layoutH3 = QHBoxLayout()

layoutH1.addWidget(question, alignment = Qt.AlignCenter)
layoutH2.addWidget(answer1, alignment = Qt.AlignCenter)
layoutH2.addWidget(answer2, alignment = Qt.AlignCenter)
layoutH3.addWidget(answer3, alignment = Qt.AlignCenter)
layoutH3.addWidget(answer4, alignment = Qt.AlignCenter)

layout_main.addLayout(layoutH1)
layout_main.addLayout(layoutH2)
layout_main.addLayout(layoutH3)
main_win.setLayout(layout_main)

answer1.clicked.connect(show_lose)
answer2.clicked.connect(show_lose)
answer3.clicked.connect(show_lose)
answer4.clicked.connect(show_win)
#handling switch clicks
 
#show the app window
main_win.show()
app.exec_()