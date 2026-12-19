from functools import wraps

def handle_errors(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ZeroDivisionError:
            print("Ошибка")
        except ValueError:
            print("Ошибка")
        except Exception as e:
            print(f"Ошибка: {e}")
    return wrapper


@handle_errors
def divide(a, b):
    return a / b


@handle_errors
def convert_to_int(value):
    return int(value)

print(divide(10, 2))      
print(convert_to_int("hello")) 