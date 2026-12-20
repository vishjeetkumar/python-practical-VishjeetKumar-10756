# Name: vishjeet kumar
# Roll Number: RU-25-10756
# Unit: 2 | Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

def calculate(op, a, b=0):
    if op == '+': return a+b
    if op == '-': return a-b
    if op == '*': return a*b
    if op == '/': return a/b
    if op == '^': return math.pow(a, b)
    if op == 'sqrt':
        if a < 0:
            raise NegativeSqrtError('Negative square root')
        return math.sqrt(a)
    if op == 'log': return math.log(a)
    if op == 'sin': return math.sin(math.radians(a))
    if op == 'cos': return math.cos(math.radians(a))
    if op == 'tan': return math.tan(math.radians(a))
    raise ValueError('Invalid operation')

history = []
while True:
    op = input('\n+, -, *, /, ^, sqrt, log, sin, cos, tan, history, exit: ')
    if op == 'exit':
        break
    if op == 'history':
        print(history)
        continue
    status = 'Failed'
    try:
        a = float(input('Enter number: '))
        b = float(input('Enter second number: ')) if op in ('+', '-', '*', '/', '^') else 0
        result = calculate(op, a, b)
        if not math.isfinite(result):
            raise OverflowError('Non-finite result')
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as e:
        print('Error:', e)
    else:
        print('Result:', result)
        history.append({'operation': op, 'a': a, 'b': b, 'result': result})
        status = 'Success'
    finally:
        print('Audit:', status)
