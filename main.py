import PyQt6.QtWidgets
import controller


def main() -> None:
    """Start the App."""
    # I used Google Search AI to find out that I need [] to fix not enough arguments
    app = PyQt6.QtWidgets.QApplication([])
    window = controller.VoteController()
    window.show()
    app.exec() #loop


if __name__ == "__main__":
    main()