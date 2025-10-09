def file_io(input_file, output_file):
    def decorator(func):
        def wrapper(*args):

            with open(input_file, 'w', encoding='utf-8') as file_in:
                for arg in args:
                    file_in.write(arg)

            result = func(*args)

            with open(output_file, 'w', encoding='utf-8') as file_out:
                file_out.write(result)

            return result
        return wrapper
    return decorator

@file_io(input_file='input.txt', output_file='output.txt')
def process_data(data):
    return data.upper()

print(process_data("seyed"))