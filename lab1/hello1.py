welcome= 'hello, Python'
def is_even(n):
    '''
    (int)-> Boolean
    Returns True if n is an even number
    >>> is_even(100)
    True
    >>> is_even(0)
    True
    '''
    return (n % 2) == 0
