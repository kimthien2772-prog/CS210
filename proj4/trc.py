# three-rail cipher
# credits: slides from class

def encrypt(msg: str) -> str:
    '''
    Encrypts a message using a three-rail transposition cipher.

    Characters from the message are distributed across three rails by cycling
    through them in order as the message is read from left to right. The
    encrypted message is created by reading all characters from the first rail,
    then the second rail, and finally the third rail.

    Args:
        msg (str): The plaintext message to be encrypted.

    Returns:
        str: The encrypted ciphertext.

    Example:
    >>> encrypted = encrypt("There is no reason anyone would want a computer in their home.")
    >>> encrypted 
    'Trinrs yeoda cpeitihehesoeoao u naournhro.e   annnwlwt mt  e m'
    '''
    r1 = ""
    r2 = ""
    r3 = ""

    index = 0
    for ch in msg:
        if index % 3 == 0:
            r1 += ch
        elif index % 3 == 1:
            r2 += ch
        else:
            r3 += ch
        index += 1

    return r1 + r2 + r3

def decrypt(msg: str) -> str:
    '''
    Decrypts a message encrypted using a three-rail transposition cipher.

    The function splits the encrypted text back into three rails and rebuilds
    the original message by taking characters from each rail in the same
    repeating order used during encryption.

    Args:
        msg (str): The encrypted ciphertext.

    Returns:
        str: The decrypted original plaintext.

    Example:
    >>> original = decrypt(encrypted)
    >>> original
    'There is no reason anyone would want a computer in their home.'
    '''
    n = len(msg)

    # number of characters per rail/horizontal lenght of rails
    r1_len = (n + 2) // 3
    r2_len = (n + 1) // 3
    r3_len = n // 3

    r1 = msg[:r1_len]
    r2 = msg[r1_len:r1_len + r2_len]
    r3 = msg[r1_len + r2_len:]

    result = ""
    i = 0
    i1 = i2 = i3 = 0

    while i < n:
        if i % 3 == 0:
            result += r1[i1]
            i1 += 1
        elif i % 3 == 1:
            result += r2[i2]
            i2 += 1
        else:
            result += r3[i3]
            i3 += 1
        i += 1

    return result