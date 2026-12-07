import PyQt6.QtWidgets
import gui
import model


class VoteController(PyQt6.QtWidgets.QMainWindow, gui.Ui_MainWindow):
    """Connects the GUI buttons to the VoteModel."""

    def __init__(self) -> None:
        """Sets the window, model and button click events."""
        super().__init__()
        self.setupUi(self)
        self.__model: model.VoteModel = model.VoteModel()

        self.button_submit.clicked.connect(self.handle_submit_vote)
        self.update_results_display()

    def get_selected_candidate(self) -> str:
        """Checks which candidate button is selected and returns the name."""
        if self.radio_laurent.isChecked():
            return "Laurent"
        elif self.radio_kwasi.isChecked():
            return "Kwasi"
        elif self.radio_jessica.isChecked():
            return "Jessica"
        return ""

    def handle_submit_vote(self) -> None:
        """Checks user input, saves the vote and updates the results."""
        voter_id: str = self.input_voter_id.text().strip()
        candidate: str = self.get_selected_candidate()

        if voter_id == "":
            self.label_status.setStyleSheet("color: red;")
            self.label_status.setText("Error: Please enter a Voter ID.")
            return

        if voter_id.isdigit() == False or len(voter_id) != 4:
            self.label_status.setStyleSheet("color: red;")
            self.label_status.setText("Error: Voter ID must be a 4-digit number.")
            return

        if candidate == "":
            self.label_status.setStyleSheet("color: red;")
            self.label_status.setText("Error: Please select a candidate.")
            return

        try:
            self.__model.record_vote(voter_id, candidate)
        except ValueError as e:
            self.label_status.setStyleSheet("color: red;")
            self.label_status.setText(f"Error: {e}")
            return

        self.label_status.setStyleSheet("color: green;")
        self.label_status.setText(f"Voted {candidate}!")
        self.clear_inputs()
        self.update_results_display()

    def clear_inputs(self) -> None:
        """Clears the text box and unchecks the candidates buttons."""
        self.input_voter_id.clear()
        # Reset all candidate buttons
        self.candidate_group.setExclusive(False)
        self.radio_laurent.setChecked(False)
        self.radio_kwasi.setChecked(False)
        self.radio_jessica.setChecked(False)
        self.candidate_group.setExclusive(True)

    def update_results_display(self) -> None:
        """Updates the results label with the current vote totals."""
        counts: dict[str, int] = self.__model.get_vote_counts()
        total: int = self.__model.get_total_votes()
        text: str = f"Laurent: {counts['Laurent']} | Kwasi: {counts['Kwasi']} | Jessica: {counts['Jessica']} | Total: {total}"
        self.label_results.setText(text)