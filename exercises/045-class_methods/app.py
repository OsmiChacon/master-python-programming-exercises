# Your code here
class MathOperations:
    pi = 3.14159

    @classmethod
    def calculate_circle_area(cls, radius):
        area = cls.pi * (radius ** 2)
        return area

    @staticmethod
    def add_numbers(num1, num2):
        return num1 + num2

resultado_area = MathOperations.calculate_circle_area(5)

print(resultado_area)
