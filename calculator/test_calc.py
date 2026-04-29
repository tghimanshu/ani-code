from pkg.calculator import Calculator

calc = Calculator()
result = calc.evaluate("3 + 7 * 2")
print(f"Result of '3 + 7 * 2': {result}")

expected = 17
if result == expected:
    print("Correct!")
else:
    print(f"Wrong! Expected {expected}, got {result}")
