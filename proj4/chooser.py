import stc 
import trc
import rot_13

def crypt(msg: str, cipher_func) -> str:
    '''
    Apply a chosen cipher function to a message.

    Args:
        msg (str): The input message.
        cipher_func (function): A cipher function such as
                                stc.encrypt, stc.decrypt,
                                trc.encrypt, trc.decrypt,
                                rot_13.encrypt, and
                                rot_13.decrypt.

    Returns:
        str: The transformed message.

    Examples:
    >>> print(crypt("ahoy, there!", stc.encrypt))
    hy hr!ao,tee
    >>> print(crypt("hy hr!ao,tee", stc.decrypt))
    ahoy, there!
    >>> print(crypt("ahoy, there!", trc.encrypt))
    aytrh,heo e!
    >>> print(crypt("aytrh,heo e!", trc.decrypt))
    ahoy, there!
    >>> print(crypt("ahoy, there!", rot_13.encrypt))
    nubl, gurer!
    >>> print(crypt("nubl, gurer!", rot_13.encrypt))
    ahoy, there!
    '''
    
    return cipher_func(msg)