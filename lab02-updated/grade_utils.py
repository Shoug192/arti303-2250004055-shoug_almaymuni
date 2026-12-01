"""A module for converting GPA into letter grades."""


def letter_grade(gpa):
    """Return the letter grade based on a GPA out of 5.00."""

    if gpa >= 4.50:
        return "A"
    elif gpa >= 3.50:
        return "B"
    elif gpa >= 2.50:
        return "C"
    elif gpa >= 1.50:
        return "D"
    else:
        return "F"
    pass
