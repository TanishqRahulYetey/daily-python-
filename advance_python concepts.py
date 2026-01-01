# decorators in python

def decorator(func):
    def wrapper():
        print('goodbye')
        func()
        print('bye bye')
    return wrapper


@decorator
def say_hello():
    print('hello')


say_hello()