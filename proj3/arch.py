import math
#credits: ch.02 slides from class

def pi_arch(num_sides: int) -> float: #the archimedes function
    '''
    Approximates the value of pi using Archimedes' method.

    The function models a regular polygon with a given number of sides
    inscribed in a unit circle. As the number of sides increases, the
    polygon's perimeter provides a closer approximation of pi.

    Args:
        num_sides (int): The number of sides of the regular polygon.

    Returns:
        float: An approximation of pi.

    Examples:
    >>> pi_arch (22)
    3.130926442012273
    >>> pi_arch (41)
    3.1385193662963218
    '''

    angle_a = 360.0 / num_sides # step 1
    half_angle = angle_a / 2 #step 2

    half_sin = math.sin(math.radians(half_angle)) #step 3
    side_sin = half_sin * 2 #step 4

    polygon_circumference = num_sides * side_sin # step 5
    pi = polygon_circumference / 2 #step 6
    return pi