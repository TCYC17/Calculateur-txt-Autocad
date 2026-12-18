"""This module contains the metric and imperial classes"""

from fractions import Fraction

def round_fractions(value, precision=32):
    frac = Fraction(value).limit_denominator(precision)
    return f"{frac.numerator}/{frac.denominator}"

class Metric:
    METRIC_SCALES = {
    "1:1": (1, 1),
    "1:2": (1, 2),
    "1:4": (1, 4),
    "1:5": (1, 5),
    "1:8": (1, 8),
    "1:10": (1, 10),
    "1:16": (1, 16),
    "1:20": (1, 20),
    "1:30": (1, 30),
    "1:40": (1, 40),
    "1:50": (1, 50),
    "1:100": (1, 100),
    "2:1": (2, 1),
    "4:1": (4, 1),
    "8:1": (8, 1),
    "10:1": (10, 1),
    "100:1": (100, 1),
    }

    METRIC_TEXT_HEIGHTS = [1.5, 2.0, 2.5, 3.0, 3.5, 5.0, 7.0]

    def __init__(self, paper_unit=1, drawing_unit=1):
        if paper_unit <= 0 or drawing_unit <= 0:
            raise ValueError("L'unité doit être supérieur à zéro.")
        self.paper_unit = paper_unit
        self.drawing_unit = drawing_unit
        self.unit = "mm"
        
    def format_output(self, value):
        return f"{round(value, 2)} {self.unit}"

class Imperial:
    IMPERIAL_SCALES = {
    "1:1": ('1"', '1"'),
    "1/128\" = 1'-0\"": ('1/128"', "1'-0\""),
    "1/64\" = 1'-0\"": ('1/64"', "1'-0\""),
    "1/32\" = 1'-0\"": ('1/32"', "1'-0\""),
    "1/16\" = 1'-0\"": ('1/16"', "1'-0\""),
    "3/32\" = 1'-0\"": ('3/32"', "1'-0\""),
    "1/8\" = 1'-0\"": ('1/8"', "1'-0\""),
    "3/16\" = 1'-0\"": ('3/16"', "1'-0\""),
    "1/4\" = 1'-0\"": ('1/4"', "1'-0\""),
    "3/8\" = 1'-0\"": ('3/8"', "1'-0\""),
    "1/2\" = 1'-0\"": ('1/2"', "1'-0\""),
    "3/4\" = 1'-0\"": ('3/4"', "1'-0\""),
    "1\" = 1'-0\"": ('1"', "1'-0\""),
    "1-1/2\" = 1'-0\"": ('1 1/2"', "1'-0\""),
    "3\" = 1'-0\"": ('3"', "1'-0\""),
    "6\" = 1'-0\"": ('6"', "1'-0\""),
    "1'-0\" = 1'-0\"": ("1'-0\"", "1'-0\""),
    }

    IMPERIAL_TEXT_HEIGHTS = ['1/16"', '3/32"', '1/8"', '3/16"', '1/4"', '3/8"', '1/2"']

    def __init__(self, paper_unit="1'-0\"", drawing_unit="1'-0\""):
        self.unit = "inches"
        self.paper_unit = self.inches_convert(paper_unit)
        self.drawing_unit = self.inches_convert(drawing_unit)
        if self.paper_unit <= 0 or self.drawing_unit <= 0:
            raise ValueError("L'unité doit être supérieur à zéro.")

    def format_output(self, value):
        return self.feet_convert(value)

    def inches_convert(self, number):
        number = number.rstrip('"')

        if "-" in number:
            feet, inches = number.split("-")
            feet = int(feet.rstrip("'"))
            feet *= 12
        else:
            feet = 0
            inches = number

        if " " not in inches:
            inches = float(Fraction(inches))
            return inches + feet

        inches, fraction = inches.split(" ")
        return feet + int(inches) + float(Fraction(fraction))

    def feet_convert(self, number):
        feet = int(number//12)
        inches = number % 12

        if not inches:
            return f"{feet}'-0\""

        inches, fraction = int(inches//1), inches % 1
        fraction = round_fractions(fraction)
        
        if fraction == "0/1":
            return f"{feet}'-{inches}\""

        if fraction == "1/1":
            inches += 1
            if inches == 12:
                feet += 1
                inches = 0
            return f"{feet}'-{inches}\""
    
        return f"{feet}'-{inches} {fraction}\""
