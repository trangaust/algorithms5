class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def build_expression_tree(tokens):
    stack = []
    for token in tokens:
        if token in '+-*/^':
            root = TreeNode(token)
            root.right = stack.pop()
            root.left = stack.pop()
            stack.append(root)
        else:
            root = TreeNode(int(token))
            stack.append(root)
    return stack.pop()

def evaluate(root):
    if root.left is None and root.right is None:
        return root.value
    left_value = evaluate(root.left)
    right_value = evaluate(root.right)
    if root.value == '+':
        return left_value + right_value
    elif root.value == '-':
        return left_value - right_value
    elif root.value == '*':
        return left_value * right_value
    elif root.value == '/':
        return left_value / right_value
    elif root.value == '^':
        return left_value ** right_value
    else:
        print(f"Неизвестный оператор: {root.value}")
        return None

def main():
    while True:
        expression = input().strip()
        if not expression:
            break
        tokens = expression.split()
        root = build_expression_tree(tokens)
        result = evaluate(root)
        print(f"Значение выражения: {result}")

if __name__ == '__main__':
    main()
