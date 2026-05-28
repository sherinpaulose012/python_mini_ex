class Calculator:

    def add(self, a, b):
        return a + b
    
    def sub(self, a, b):
        return a - b
    
    def div(self, a, b):
        return a / b
    
    def prod(self, a, b):
        return a * b

c = Calculator()

print("Addition:", c.add(10, 15))
print("Subtraction:", c.sub(10, 15))
print("Multiplication:", c.prod(10, 15))
print("Division:", c.div(10, 15))