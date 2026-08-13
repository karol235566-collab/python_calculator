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

def modulus(a, b):
    if b == 0:
        print("Nie można obliczyć reszty z dzielenia przez zero!")
        return None
    return a % b

def exponentiate(a, b):
    return a ** b   

print("Wynik dodawania:", add(5, 3))
print("Wynik odejmowania:", subtract(10, 4))
print("Wynik mnożenia:", multiply(6, 7))
print("Wynik dzielenia:", divide(10, 2))
print("Wynik reszty z dzielenia:", modulus(10, 3))
print("Wynik potęgowania:", exponentiate(2, 3))