#4.1 Count Smaller Items
def count_smaller(lst: list, item: int) -> int:
    '''
    Recursively counts how many elements in a sorted list
    are smaller than the given item.

    Args:
        lst (list): A list of integers (assumed sorted in ascending order).
        item (int): The value to compare against.

    Returns:
        int: The number of elements in lst that are smaller than item.
    Examples:
    >>> count_smaller([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5)
    4
    >>> count_smaller([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1)
    0
    >>> count_smaller([], 5)
    0
    '''
    if lst == []:
        return 0
    elif lst[0] >= item:
        return 0
    else:
        return 1 + count_smaller(lst[1:], item)
    
#4.2 Palindromes
def is_palindrome(s: str) -> bool:
    '''
    Recursively determines whether a string is a palindrome.

    Args:
        s (str): The input string to check.

    Returns:
        bool: True if the string is a palindrome, False otherwise.

    Examples:
    >>> is_palindrome('racecar')
    True
    >>> is_palindrome('racecars')
    False
    '''
    # Base Case
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False

    # Recursive case that checks the middle
    return is_palindrome(s[1:-1])

#4.3 Average Word Length
def avg_word_length(lst: list, length: int = 0, count: int = 0) -> float:
    '''
    Recursively computes the average length of words in a list.

    Args:
        lst (list): A list of strings.
        length (int, optional): Running total of character lengths.
        count (int, optional): Running count of words.

    Returns:
        float: The average word length rounded to one decimal place.
               Returns 0.0 if the list is empty.

    Examples:
    >>> avg_word_length(['hello', 'world'])
    5.0
    >>> avg_word_length(['hello', 'world', 'meh'])
    4.3
    '''
    if lst == []:
        if count == 0:
            return 0.0
        return round(length / count, 1)
    
    # Recursive case with updated total length and word count
    return avg_word_length(lst[1:], length + len(lst[0]), count + 1)

#4.4 Flattening a List
def flatten(lst: list) -> list:
    '''
    Recursively flattens a nested list into a single-level list.

    Args:
        lst (list): A list containing elements and/or nested lists.

    Returns:
        list: A new flattened list containing all elements
              in their original order.

    Examples:
    >>> flatten([1, 2, 3])
    [1, 2, 3]
    >>> flatten([1, [2, 3], 4])
    [1, 2, 3, 4]
    >>> flatten([1, [2, [3, 4, [5], 6], 7], 8])
    [1, 2, 3, 4, 5, 6, 7, 8]
    '''
    if lst == []:
        return []
    
    first = lst[0]
    rest = lst[1:]

    if isinstance(first, list):
        return flatten(first) + flatten(rest)
    else:
        return [first] + flatten(rest)