import math

class Calculator:
    def __init__(self):
        pass
    def add(self, x1, x2):
        if x1 is None or x2 is None:
            raise TypeError('Error')
        return x1 + x2
    def multiply(self, x1, x2):
        if x1 is None or x2 is None:
            raise TypeError('Error')
        return x1 * x2

    def subtract(self, x1, x2):
        if x1 is None or x2 is None:
            raise TypeError('Error')
        return x1 - x2
    
    def divide(self, x1, x2):
        if x1 is None or x2 is None:
            raise TypeError("Error")
        if x2 == 0:
            raise ZeroDivisionError("Error")
        return x1 / x2

    #Возведение в степень
    def exponentiation(self, x1, x2):
        if x1 is None or x2 is None:
            raise TypeError("Error")
        return math.pow(x1, x2)
    
    #Корень
    def root(self, x1):
        if x1 is None:
            raise TypeError("Error")
        if x1 < 0:
            raise ValueError("Error")
        return math.sqrt(x1)
    
    #Модуль
    def module(self, x1):
        if x1 is None:
            raise TypeError("Error")
        return abs(x1)

