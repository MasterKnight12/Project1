# I used YT video to guide me into making a GUI: https://youtu.be/s72xCnaidso

import PyQt6.QtCore
import PyQt6.QtWidgets


class Ui_MainWindow:
    """This makes how the app looks like."""
    def setupUi(self, MainWindow: PyQt6.QtWidgets.QMainWindow) -> None:
        """Build and arrange all widgets on the main window."""
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(400, 380)
        MainWindow.setWindowTitle("Candidate Voting App")

        self.centralwidget = PyQt6.QtWidgets.QWidget(parent=MainWindow)
        self.layout = PyQt6.QtWidgets.QVBoxLayout(self.centralwidget)

        # Title
        self.label_title = PyQt6.QtWidgets.QLabel("Vote Selection")
        self.label_title.setAlignment(PyQt6.QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_title.setStyleSheet("font-size: 16px; font-weight: bold;")
        self.layout.addWidget(self.label_title)

        # Voter ID input
        self.label_id = PyQt6.QtWidgets.QLabel("Enter Voter ID (4-digit number):")
        self.layout.addWidget(self.label_id)

        self.input_voter_id = PyQt6.QtWidgets.QLineEdit()
        self.input_voter_id.setPlaceholderText("example: 1024")
        self.layout.addWidget(self.input_voter_id)

        # Candidate radio buttons
        self.label_candidates = PyQt6.QtWidgets.QLabel("Select a Candidate:")
        self.layout.addWidget(self.label_candidates)

        self.radio_laurent = PyQt6.QtWidgets.QRadioButton("Laurent")
        self.radio_kwasi = PyQt6.QtWidgets.QRadioButton("Kwasi")
        self.radio_jessica = PyQt6.QtWidgets.QRadioButton("Jessica")

        # Creates the Buttons
        self.candidate_group = PyQt6.QtWidgets.QButtonGroup(MainWindow)
        self.candidate_group.addButton(self.radio_laurent)
        self.candidate_group.addButton(self.radio_kwasi)
        self.candidate_group.addButton(self.radio_jessica)

        self.layout.addWidget(self.radio_laurent)
        self.layout.addWidget(self.radio_kwasi)
        self.layout.addWidget(self.radio_jessica)

        # Submit Button
        self.button_submit = PyQt6.QtWidgets.QPushButton("Submit Vote")
        self.layout.addWidget(self.button_submit)

        # Status
        self.label_status = PyQt6.QtWidgets.QLabel("")
        self.label_status.setAlignment(PyQt6.QtCore.Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(self.label_status)

        # Results display
        self.label_results = PyQt6.QtWidgets.QLabel("Results will appear here.")
        self.label_results.setAlignment(PyQt6.QtCore.Qt.AlignmentFlag.AlignCenter)
        self.label_results.setStyleSheet("font-weight: bold; margin-top: 10px;")
        self.layout.addWidget(self.label_results)

        MainWindow.setCentralWidget(self.centralwidget)