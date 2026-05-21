class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def find_min(node):
    if node is None:
        return None

    current = node

    while current.left:
        current = current.left

    return current.key


# Створення дерева
root = Node(20)
root.left = Node(10)
root.right = Node(30)
root.left.left = Node(5)
root.left.right = Node(15)

print("Мінімальне значення:", find_min(root))