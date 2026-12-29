from datetime import datetime
from functools import wraps

def log_operations(func):

    @wraps(func)
    def wrapper(*args,**kwargs):
        with open("activity.log","a") as file:
            time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            file.write(f"{time}-{func.__name__} executed\n")

        return func(*args,**kwargs)
    return wrapper


def admin_required(func):

    @wraps(func)
    def wrapper(self, *args, **kwargs):

        if not self.is_admin:
            print("Access Denied! Admin login required.")
            return

        return func(self, *args, **kwargs)

    return wrapper

        