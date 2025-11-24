import math
import sys
import re

# This is Tokenizer
TOKEN_REGEX = re.compile(r'\s*(?:(\d+(?:\.\d+)?)|([A-Za-z_]\w*)|(\^|\+|\-|\*|/|\(|\)))')

def tokenize(expr):
    tokens = []
    i = 0
    while i < len(expr):
        m = TOKEN_REGEX.match(expr, i)
        if not m:
            raise ValueError(f"Invalid token at position {i}: '{expr[i:]}'")
        num, ident, op = m.groups()
        if num:
            tokens.append(('NUMBER', num))
        elif ident:
            tokens.append(('IDENT', ident))
        else:
            tokens.append(('OP', op))
        i = m.end()
    # converting unary minus: mark as 'u-' where appropriate
    out = []
    prev_type = 'OP'  # treating start as after an operator
    for ttype, val in tokens:
        if ttype == 'OP' and val == '-' and prev_type in ('OP', '('):
            out.append(('OP', 'u-'))
            prev_type = 'OP'
        else:
            out.append((ttype, val))
            prev_type = '(' if (ttype == 'OP' and val == '(') else ('OP' if ttype == 'OP' else 'NUMBER')
    return out

#Shunting-yard to RPN
PREC = {'+':1, '-':1, '*':2, '/':2, '^':3, 'u-':4}
RIGHT_ASSOC = {'^', 'u-'}

def shunting_yard(tokens):
    output = []
    ops = []
    for ttype, val in tokens:
        if ttype == 'NUMBER':
            output.append(val)
        elif ttype == 'IDENT':
            # treating identifiers as functions with no args for now (could be extended)
            ops.append(val)
        elif ttype == 'OP':
            if val == '(':
                ops.append(val)
            elif val == ')':
                while ops and ops[-1] != '(':
                    output.append(ops.pop())
                if not ops or ops[-1] != '(':
                    raise ValueError("Mismatched parentheses")
                ops.pop()  # pop '('
                # if top is a function name, pop it to output
                if ops and isinstance(ops[-1], str) and re.match(r'[A-Za-z_]\w*', ops[-1]):
                    output.append(ops.pop())
            else:
                while ops and ops[-1] != '(' and ops[-1] in PREC:
                    top = ops[-1]
                    if (PREC[top] > PREC[val]) or (PREC[top] == PREC[val] and val not in RIGHT_ASSOC):
                        output.append(ops.pop())
                    else:
                        break
                ops.append(val)
        else:
            raise ValueError(f"Unknown token type: {ttype}")
    while ops:
        top = ops.pop()
        if top in ('(', ')'):
            raise ValueError("Mismatched parentheses")
        output.append(top)
    return output

# RPN evaluation 
def eval_rpn(rpn):
    stack = []
    for tok in rpn:
        if re.fullmatch(r'\d+(?:\.\d+)?', str(tok)):
            stack.append(float(tok))
        elif tok == 'u-':
            if not stack:
                raise ValueError("Unary operator error")
            a = stack.pop()
            stack.append(-a)
        elif tok in ('+', '-', '*', '/', '^'):
            if len(stack) < 2:
                raise ValueError("Not enough operands")
            b = stack.pop(); a = stack.pop()
            if tok == '+': stack.append(a + b)
            elif tok == '-': stack.append(a - b)
            elif tok == '*': stack.append(a * b)
            elif tok == '/':
                if b == 0:
                    raise ZeroDivisionError("Division by zero")
                stack.append(a / b)
            elif tok == '^':
                stack.append(a ** b)
        else:
            # supporting simple functions like sin, cos, log if present
            if tok.lower() == 'sin':
                if not stack: raise ValueError("sin needs one argument")
                stack.append(math.sin(stack.pop()))
            elif tok.lower() == 'cos':
                if not stack: raise ValueError("cos needs one argument")
                stack.append(math.cos(stack.pop()))
            elif tok.lower() == 'log':
                if not stack: raise ValueError("log needs one argument")
                stack.append(math.log(stack.pop()))
            else:
                raise ValueError(f"Unknown operator/function '{tok}'")
    if len(stack) != 1:
        raise ValueError("Invalid expression (stack has extra items)")
    return stack[0]

#Main evaluate function 
def evaluate(expr):
    tokens = tokenize(expr)
    rpn = shunting_yard(tokens)
    result = eval_rpn(rpn)
    return result

# CLI
if __name__ == '__main__':
    if len(sys.argv) > 1:
        expr = ' '.join(sys.argv[1:])
        try:
            print(evaluate(expr))
        except Exception as e:
            print("Error:", e)
    else:
        print("Expression evaluator CLI. Type 'quit' or Ctrl+C to exit.")
        try:
            while True:
                s = input("expr> ").strip()
                if not s:
                    continue
                if s.lower() in ('quit','exit'):
                    break
                try:
                    print(evaluate(s))
                except Exception as e:
                    print("Error:", e)
        except KeyboardInterrupt:
            print("\nBye.")
