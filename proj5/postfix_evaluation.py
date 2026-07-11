# Project 5: Postfix Notation 

# Reverse Polish notation
# credits: https://en.wikipedia.org/wiki/Reverse_Polish_notation, https://www.youtube.com/watch?v=FgtzHzkDNU0, https://docs.python.org/3/library/index.html

def is_operand(operand:str) -> bool:
    try:
        float(operand)
        return True
    except ValueError:
        return False
    
def is_operator(operator:str) -> bool:
    return operator in ['+','-','*','/']

def apply_operator(op:str, oper_1:float, oper_2:float) -> float:
    if '+' in op:
        answer = oper_1 + oper_2
    elif '-' in op:
        answer = oper_1 - oper_2
    elif '*' in op:
        answer = oper_1 * oper_2
    elif '/' in op:
        answer = oper_1 / oper_2
    else:
        answer = "Not A Real Operator"
    return answer

def eval_postfix(expr_str:str) -> float:
    lst = list(expr_str.split())
    counted_list = []
    for i in range(len(lst)):
        nd_or_tor = is_operand(lst[i])
        if nd_or_tor == True:
            counted_list.append(float(lst[i]))
        else:
            previous_calculation = apply_operator(lst[i], counted_list[-2], counted_list[-1])
            counted_list.pop()
            counted_list.pop()
            counted_list.append(previous_calculation)

    if len(counted_list) == 1:
        return counted_list[0]
    else:
        print('error on postfix expression')
    

'''
Examples:
>>> is_operand("3")
True
>>> is_operand("3.5")
True
>>> is_operand("a")
False
>>> is_operator("3")
False
>>> is_operator("+")
True
>>> is_operator("!")
False
>>> apply_operator("*", 3, 4)
12
>>> apply_operator("/", 4, 2)
2.0
>>> eval_postfix("3 4 +")
7.0
>>> eval_postfix("3 4 + 7 *")
49.0
>>> eval_postfix("3 3.5 4 + 7 * /")
0.05714285714285714
>>> eval_postfix("3 3.5 4 +")
'error on postfix expression'
'''