import ast
import operator


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression: str):
    try:
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)):
                    return node.value
                raise ValueError("Only numbers are allowed")

            if isinstance(node, ast.UnaryOp):
                op = OPERATORS.get(type(node.op))
                if op is None:
                    raise ValueError("Operator not allowed")
                return op(evaluate(node.operand))

            if isinstance(node, ast.BinOp):
                op = OPERATORS.get(type(node.op))
                if op is None:
                    raise ValueError("Operator not allowed")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Exponent too large")

                return op(left, right)

            raise ValueError("Invalid expression")

        result = evaluate(tree)

        if isinstance(result, (int, float)) and abs(result) > 1e100:
            raise ValueError("Result too large")

        return result

    except Exception as e:
        return f"Calculation error: {e}"
