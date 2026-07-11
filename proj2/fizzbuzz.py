def fb(n):
    """
    If n is divisible by 3, return “fizz”.
    If it is divisible by 5, return “buzz”.
    If it is divisible by both 3 and 5, return “fizzbuzz”.
    Otherwise, just return the number.

    Parameters:
        n (int): A decimal integer

    Returns:
        n, ‘fizz’, or ‘buzz’
    """

    # Your implementation goes here.
    # implemented the fb function logic

    # check for divisibility by both 3 and 5
    if n % 3 == 0 and n % 5 == 0:
        return "fizzbuzz"
    
    # check for divisibility by 3
    if n % 3 == 0:
        return "fizz"
    
    # check for divisibility by 5
    if n % 5 == 0:
        return "buzz"
    
    #return number if none of the above conditions are met
    return n

def fbloop(num):
    """
    Loop from 1 to num executing fb

    Parameters:
        num: the last number to include in the loop

    Returns:
        None
    """

    # Your implementation goes here.
    # loop from 1 through num (inclusive)
    for i in range (1, num + 1):
        # call fb for each value and print the returned result
        print(fb(i))

    print("Game over!")

# execute the function fbloop and make sure you get
# the expected results

if __name__ == '__main__':
    fbloop(15)