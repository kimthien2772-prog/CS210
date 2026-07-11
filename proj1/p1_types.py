import math
# Sources: 
# Real number properties list:
# https://mathbitsnotebook.com/Algebra1/RealNumbers/RNProp.html
# Python floating-point background:
# https://docs.python.org/3/tutorial/floatingpoint.html
# https://docs.python.org/3/library/functions.html



# ex1. distributive property
# credit: https://mathbitsnotebook.com/Algebra1/RealNumbers/RNProp.html
# expectations: in real math, a(b+c) should always equal ab + ac, but the floating point rounding can cause it to return as False in python.
a = 22
b = 0.1
c = 0.2
print(a * (b + c) == a * b + a * c)

# ex2. associative property of addition
# credit: https://mathbitsnotebook.com/Algebra1/RealNumbers/RNProp.html
# expectations: in real math, a + (b + c) would equal (a + b) + c, but the floating point rounding can make this not true in Python.
a = 0.1
b = 0.2
c = 0.3
print(a + (b + c) == (a + b) + c)

# ex3. multiplication property of equality
# credit: https://mathbitsnotebook.com/Algebra1/RealNumbers/RNProp.html
# expectations: in real math, a * c = b * c if a = b, but the floating point rounding can cause this to be False in Python.
a = 10.5
b = 20.6
c = 40.1
print(a * c == b * c)

# ex4. division property of equality
# credit: https://mathbitsnotebook.com/Algebra1/RealNumbers/RNProp.html
# expectations: If a equals b, then dividing both by the same c, a non-zero number, should keep them equal. Howver, floating point values will cause this to be False in Python.
a = float('nan')
b = float('nan')
c = 5
print((a == b) and (a / c == b / c))

# ex5. law of trichotomy
# credit: https://mathbitsnotebook.com/Algebra1/RealNumbers/RNProp.html , https://docs.python.org/3/library/functions.html
# expectations: Using NaN makes this statement false because NaN is not a real number.
# I could not find any real number for which the law of trichotomy fails.
a = float('nan')
b = 8.0
print((a < b) or (a == b) or (a > b))