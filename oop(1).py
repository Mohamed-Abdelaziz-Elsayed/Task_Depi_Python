class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b != 0:
            return self.a / self.b
        else:
            return "Error"

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

calc = Calculator(num1, num2)

print("addition:", calc.add())
print("subtraction:", calc.subtract())
print("multiplication:", calc.multiply())
print("division:", calc.divide())
