class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def sum_tree(node):
    if node is None:
        return 0

    return node.key + sum_tree(node.left) + sum_tree(node.right)


# Створення дерева
root = Node(20)
root.left = Node(10)
root.right = Node(30)
root.left.left = Node(5)
root.left.right = Node(15)

print("Сума всіх нодів:", sum_tree(root))