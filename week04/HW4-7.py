# 1
def add(a, b, /):
    return a + b

print(add(3, 5))

# 2
def show_info(*, name, age):
    print(name)
    print(age)

show_info(name="Ali", age=25)
# 3

def calculator(a, b, /, *, operator):
    if operator == '+':
        return a + b
    elif operator == '-':
        return a - b
    elif operator == '*':
        return a * b
    elif operator == '/':
        if b == 0:
            return "taqsim be 0 mojaz nist"
        return a / b
    else:
        return "❌"
