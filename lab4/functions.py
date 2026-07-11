def hello(first_name):
    '''
    TODO:
    (str) -> NoneType

    Takes in a name, prints "Hello, name!",
    and returns None

    Examples:
    >>> hello("Dolly")
    Hello, Dolly!
    None
    >>> hello("Jonny")
    Hello, Jonny!
    None
    '''
    print("Hello, " + first_name + "!")
    return None

def ciao(first_name):
    '''
    TODO:
    (str) -> NoneType
    
    Takes in a name, prints "Ciao, name!",
    and returns None

    Examples:
    >>> ciao("Dolly")
    Ciao, Dolly!
    None
    >>> ciao("Jonny")
    Ciao, Jonny!
    None
    '''
    print("Ciao, " + first_name + "!")
    return None

# section 2.2
def greeting(f, s):
    '''
    (func, str) -> NoneType

    Calls the function f on string s,
    prints the greeting,
    then prints the function name.

    Examples:
    >>> greeting(hello, 'Orange')
    Calling hello
    Hello, Orange!
    '''
    print(f"Calling {f.__name__}")
    f(s)
    f.__name__
    return None

# section 2.3
def add_3(a, b, c):
    return a + b + c

def mult_3(a, b, c):
    return a * b * c

def high_order_function(f, a, b, c):
    result = f(a, b, c)

    print(f"Function: {f.__name__}")
    print(f"{f.__name__}({a}, {b}, {c}) = {result}")

    return result