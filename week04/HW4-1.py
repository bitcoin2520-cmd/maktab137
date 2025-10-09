from datetime import datetime

def restrict_hours(start, end):
    def decorator(func):
        def wrapper(*args, **kwargs):
            hour = datetime.now().hour
            if start <= hour < end:
                func(*args, **kwargs)
            else:
                print(f"the time is {hour} this function working from {start} to {end}")
        return wrapper
    return decorator

@restrict_hours(start=9, end=17)
def do_work():
    print("working ...")

do_work()
