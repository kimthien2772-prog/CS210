# 2.1 Counting Vowels
def get_vowel_count(s: str) -> int:
    '''
    Recursively counts the number of vowels in a string.
    Vowels: a, e, i, o, u (case insensitive).

    Args:
        s (str): The input string.

    Returns:
        int: The number of vowel characters in the string.

    Examples:
    >>> print(get_vowel_count("hello"))
    2
    >>> print(get_vowel_count("Recursion"))
    4
    '''
    # Base Case
    if s == "":
        return 0

    vowellist = "aeiouAEIOU"
    
    if s[0] in vowellist:
        return 1 + get_vowel_count(s[1:])
    else:
        return get_vowel_count(s[1:])

# 2.2 Recursive Multiplication
def multiply(a: float, b: int) -> float:
    '''
    Recursively multiplies a float by a positive integer
    using only addition.

    Args:
        a (float): The number to be multiplied.
        b (int): A non-negative integer multiplier.

    Returns:
        float: The result of a multiplied by b.

    Examples:
    >>> print(multiply(2.5, 3))
    7.5
    >>> print(multiply(4, 5))
    20
    '''
    # Base Case
    if b == 0:
        return 0

    # Recursive Case (only + allowed)
    return a + multiply(a, b - 1)

# 2.3 Deep List Reversal
def deep_reverse(a_list: list) -> list:
    '''
    Recursively reverses a list and any nested lists inside it.

    Args:
        a_list (list): A list containing elements and/or nested lists.

    Returns:
        list: A new list that is the deep reversal of the input list.

    Example:
    >>> deep_reverse([1, 2, 3])
    [3, 2, 1]
    >>> deep_reverse([1, [2, 3], 4])
    [4, [3, 2], 1]
    >>> deep_reverse([1, [2, [3, 4], [5, [6, 7], 8]]])
    [[[8, [7, 6], 5], [4, 3], 2], 1]
    '''
    # Base Case
    if a_list == []:
        return []
    
    first = a_list[0]
    rest_reversed = deep_reverse(a_list[1:])
    
    if isinstance(first, list):
        first = deep_reverse(first)
    
    return rest_reversed + [first]