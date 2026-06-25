class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b


class ExpressionParser:
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}

    def to_postfix(self, expression):
        output = []
        stack = []
        tokens = self.tokenize(expression)

        for token in tokens:
            if token.isdigit():
                output.append(token)
            elif token in self.precedence:
                while (stack and stack[-1] != '(' and
                       self.precedence[stack[-1]] >= self.precedence[token]):
                    output.append(stack.pop())
                stack.append(token)
            elif token == '(':
                stack.append(token)
            elif token == ')':
                while stack and stack[-1] != '(':
                    output.append(stack.pop())
                stack.pop()

        while stack:
            output.append(stack.pop())

        return output

    def tokenize(self, expression):
        return expression.replace(" ", "").replace("+", " + ")\
                         .replace("-", " - ")\
                         .replace("*", " * ")\
                         .replace("/", " / ")\
                         .replace("(", " ( ")\
                         .replace(")", " ) ").split()

    def evaluate_postfix(self, tokens):
        calc = Calculator()
        stack = []

        for token in tokens:
            if token.isdigit():
                stack.append(int(token))
            else:
                b = stack.pop()
                a = stack.pop()

                if token == '+':
                    stack.append(calc.add(a, b))
                elif token == '-':
                    stack.append(calc.subtract(a, b))
                elif token == '*':
                    stack.append(calc.multiply(a, b))
                elif token == '/':
                    stack.append(calc.divide(a, b))

        return stack[0]


# MAIN PROGRAM
if __name__ == "__main__":
    parser = ExpressionParser()
    expr = input("Enter expression (e.g. 3 + 5 * 2): ")

    postfix = parser.to_postfix(expr)
    result = parser.evaluate_postfix(postfix)

    print("Result:", result)