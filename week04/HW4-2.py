def to_string(func):
    def wrapper(*args):
        new_args = [str(arg) for arg in args]
        return func(*new_args)
    return wrapper

def print_lengths(func):
    def wrapper(*args):
        for arg in args:
            print(f" tool string: {len(str(arg))}")
        return func(*args)
    return wrapper

@print_lengths
@to_string
def main(name, age):
    print(f"hi {name} your age is {age}")

main("Ali", 25)

