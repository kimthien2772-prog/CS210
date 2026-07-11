# simple transposition cipher
# credits: ch.03 slides, code files in Canvas

def encrypt(msg:str)->str:
    '''
    Encrypts a message using an odd-even (two-rail) transposition cipher.

    The function separates the characters of the input string into two groups:
    characters at even indices and characters at odd indices. The encrypted
    message is formed by concatenating the even-indexed characters first,
    followed by the odd-indexed characters.

    Args:
        msg (str): The plaintext message to be encrypted.

    Returns:
        str: The encrypted ciphertext.

    Example:
    >>> encrypted = encrypt("It was a dark and stormy night")
    >>> encyrpted
    'twsadr n tryngtI a  akadsom ih'
    '''
    even_chars = ""
    odd_chars = ""
    char_count = 0
    for ch in msg:
        if char_count % 2 == 0:
            even_chars = even_chars + ch
        else:
            odd_chars = odd_chars + ch
        char_count = char_count + 1
    cipher_text = odd_chars + even_chars
    return cipher_text

def decrypt(msg:str)->str:
    '''
    Decrypts a message that was encrypted using an odd-even transposition cipher.
   
    The function assumes the input string is already encrypted by placing all
    even-indexed characters first, followed by all odd-indexed characters.
    It reconstructs the original message by interleaving characters from the
    two halves of the encrypted string.
    
    Args:
        msg (str): The encrypted ciphertext.
    
    Returns:
        str: The original decrypted plaintext message.

    Example:
    >>> original = decrypt(encrypted)
    >>> original
    'It was a dark and stormy night'
    '''
    half_length = len(msg) // 2
    odd_chars = msg[:half_length]
    even_chars: str = msg[half_length:]
    plain_text = ""
   
    for i in range(len(odd_chars)):
        plain_text += even_chars[i]
        plain_text += odd_chars[i]

    if len(odd_chars) < len(even_chars):
            plain_text += even_chars[-1]
        
    return plain_text