"""The Person and Student classes."""


class Person:
    """A person with a name."""

    def __init__(self, name: str) -> None:
        """
        Set up a person.
        :param name: The person's name.
        """
        self.__name = name

    def get_name(self) -> str:
        """
        Get the person's name.
        :return: The person's name.
        """
        return self.__name


class Student(Person):
    """A student is a person who also has a score."""

    def __init__(self, name: str, score: int) -> None:
        """
        Set up a student.
        :param name: The student's name.
        :param score: The student's score (0-100).
        """
        super().__init__(name)
        self.__score = score

    def get_score(self) -> int:
        """
        Get the student's score.
        :return: The student's score.
        """
        return self.__score

    def get_grade(self, best_score: int) -> str:
        """
        Work out the student's letter grade compared to the best score.
        :param best_score: The highest score in the class.
        :return: 'A', 'B', 'C', 'D', or 'F'.
        """
        if self.__score >= best_score - 10:
            return 'A'
        elif self.__score >= best_score - 20:
            return 'B'
        elif self.__score >= best_score - 30:
            return 'C'
        elif self.__score >= best_score - 40:
            return 'D'
        else:
            return 'F'
