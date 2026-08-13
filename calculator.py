def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        print("Nie można dzielić przez zero!")
        return None
    return a / b

print("Wynik dodawania:", add(5, 3))
print("Wynik odejmowania:", subtract(10, 4))
print("Wynik mnożenia:", multiply(6, 7))
print("Wynik dzielenia:", divide(10, 2))