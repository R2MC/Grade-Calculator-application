"""The logic behind the Grade Calculator window."""

import csv

from PyQt6.QtWidgets import QMainWindow

from gui import Ui_MainWindow
from student import Student

FILE_NAME = 'grades.csv'


class Logic(QMainWindow, Ui_MainWindow):
    """Handles button clicks, checks input, and saves students to a CSV file."""

    def __init__(self) -> None:
        """Set up the window, connect the buttons, and load saved students."""
        super().__init__()
        self.setupUi(self)

        self.__students = []

        self.button_add.clicked.connect(lambda: self.add_student())
        self.button_clear.clicked.connect(lambda: self.clear_students())

        self.load_students()
        self.show_results()

    def add_student(self) -> None:
        """Check the name and score the user typed, then add the student."""
        name = self.input_name.text().strip()
        score_text = self.input_score.text().strip()

        if name == '':
            self.label_message.setText('Please enter a name.')
            return
        if not name.replace(' ', '').isalpha():
            self.label_message.setText('Name can only have letters and spaces.')
            return
        if self.name_exists(name):
            self.label_message.setText(f'{name} is already in the list.')
            return
        if score_text == '':
            self.label_message.setText('Please enter a score.')
            return

        try:
            score = int(score_text)
        except ValueError:
            self.label_message.setText('Score must be a whole number.')
            return

        if score < 0 or score > 100:
            self.label_message.setText('Score must be between 0 and 100.')
            return

        self.__students.append(Student(name, score))
        self.save_students()
        self.show_results()

        self.input_name.clear()
        self.input_score.clear()
        self.input_name.setFocus()

    def name_exists(self, name: str) -> bool:
        """
        Check if a student with this name is already in the list.
        Capital letters don't matter, so "bob" and "Bob" count as the same name.
        :param name: The name to look for.
        :return: True if the name is already used, False if not.
        """
        for student in self.__students:
            if student.get_name().lower() == name.lower():
                return True
        return False

    def clear_students(self) -> None:
        """Remove every student and save the empty list."""
        self.__students = []
        self.save_students()
        self.show_results()

    def get_best_score(self) -> int:
        """
        Find the highest score.
        :return: The best score, or 0 if there are no students.
        """
        best_score = 0
        for student in self.__students:
            if student.get_score() > best_score:
                best_score = student.get_score()
        return best_score

    def show_results(self) -> None:
        """Show every student with their grade, plus the best score."""
        self.list_results.clear()

        if len(self.__students) == 0:
            self.label_best.setText('Best score: none yet')
            return

        best_score = self.get_best_score()
        for number, student in enumerate(self.__students, start=1):
            grade = student.get_grade(best_score)
            self.list_results.addItem(f'Student {number}: {student.get_name()} - '
                                      f'score {student.get_score()}, grade {grade}')
        self.label_best.setText(f'Best score: {best_score}')

    def save_students(self) -> None:
        """Write all students and their grades to the CSV file."""
        best_score = self.get_best_score()
        try:
            with open(FILE_NAME, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['Name', 'Score', 'Grade'])
                for student in self.__students:
                    writer.writerow([student.get_name(), student.get_score(),
                                     student.get_grade(best_score)])
            self.label_message.setText('')
        except OSError:
            self.label_message.setText(f'Could not save {FILE_NAME}. Is it open in Excel?')

    def load_students(self) -> None:
        """Read saved students from the CSV file, if it exists."""
        try:
            with open(FILE_NAME, 'r', newline='') as file:
                reader = csv.reader(file)
                for row in reader:
                    try:
                        self.__students.append(Student(row[0], int(row[1])))
                    except (ValueError, IndexError):
                        pass
        except FileNotFoundError:
            pass
        except OSError:
            self.label_message.setText(f'Could not read {FILE_NAME}.')
