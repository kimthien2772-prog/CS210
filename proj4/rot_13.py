# rot-13 cipher
# credits: https://en.wikipedia.org/wiki/ROT13, substitution_modif.py on Canvas, slides from class

import codecs
def encrypt(msg: str) -> str:
    '''
    Encrypt a message using the ROT13 cipher.

    The message is first converted to lowercase. Only lowercase
    letters (a–z) are transformed. All spaces and punctuation
    remain unchanged.

    Args:
        msg (str): The message to encrypt.

    Returns:
        str: The ROT13-encrypted message.

    Examples:
    >>> encrypted = encrypt("Two driven jocks help fax my big quiz")
    >>> encrypted
    'gjb qevira wbpxf uryc snk zl ovt dhvm'
    '''

    alphabet = "abcdefghijklmnopqrstuvwxyz"
    key = "nopqrstuvwxyzabcdefghijklm"

    msg = msg.lower()
    result = ""

    for ch in msg:
        if 'a' <= ch <= 'z':
            # convert character to its alphabetical index (0–25)
            shifted = ord(ch) - ord('a')
            # apply the ROT13 shift and wrap around if needed
            shifted = (shifted + 13) % 26
            # convert the new index back into a character
            result += chr(shifted + ord('a'))
        else:
            # leave non-letter characters unchanged
            result += ch

    return result

def decrypt(msg: str) -> str:
    '''
    Decrypt a ROT13-encrypted message.

    Args:
        msg (str): The encrypted message.

    Returns:
        str: The original decrypted message.

    Examples:
    >>> original = encrypt(encrypted)
    >>> original
    'two driven jocks help fax my big quiz'
    '''

    return encrypt(msg)