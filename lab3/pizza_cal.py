import doctest
import math

def circle_area(diameter):
    '''
    circle_area(num)
    The circle of the area gets returned 
    Diameter gets converted radius using the formula area = math.pi * r**2

    Examples: 
    >>> circle_area(20)
    314.1592653589793
    >>> circle_area(40)
    1256.6370614359173
    '''
    
    r = diameter / 2
    area = math.pi * r**2
    return area

def pizza_CPSI(diameter, cost):
    '''
    (int, num) -> float
    Calculates and returns the cost per square inch,
    given the diameter and cost of a pizza.

    Examples:
    >>> pizza_CPSI(14, 18)
    0.117
    >>> pizza_CPSI(14, 20.25)
    0.132
    '''
    
    area = circle_area (diameter)
    cost_per_inch =  cost / area
    cost_per_inch = round(cost_per_inch, 3)
    return cost_per_inch

print (doctest.testmod())
