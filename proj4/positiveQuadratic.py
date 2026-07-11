import math

def positiveQuadratic(a, b, c):
    discriminant = b**2 - 4*a*c
    result = (-b + math.sqrt(discriminant)) / (2 * a)
    return result

print(positiveQuadratic(1, -3, 2))