"""Starts the Grade Calculator application."""

from PyQt6.QtWidgets import QApplication

from logic import Logic


def main() -> None:
    """Create the application, show the main window, and run until it is closed."""
    application = QApplication([])
    window = Logic()
    window.show()
    application.exec()


if __name__ == '__main__':
    main()
