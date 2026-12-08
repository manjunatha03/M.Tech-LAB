
# AVL TREE IMPLEMENTATION IN PYTHON

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


def height(node):
    if node is None:
        return 0
    return node.height


def get_balance(node):
    if node is None:
        return 0
    return height(node.left) - height(node.right)


# Right Rotation (LL Case)
def right_rotate(y):
    x = y.left
    t2 = x.right

    x.right = y
    y.left = t2

    y.height = 1 + max(height(y.left), height(y.right))
    x.height = 1 + max(height(x.left), height(x.right))

    return x


# Left Rotation (RR Case)
def left_rotate(x):
    y = x.right
    t2 = y.left

    y.left = x
    x.right = t2

    x.height = 1 + max(height(x.left), height(x.right))
    y.height = 1 + max(height(y.left), height(y.right))

    return y


# Insert Operation
def insert(root, key):
    if root is None:
        return Node(key), None

    if key < root.key:
        root.left, rotation = insert(root.left, key)
    elif key > root.key:
        root.right, rotation = insert(root.right, key)
    else:
        print("Duplicate values are not allowed")
        return root, None

    root.height = 1 + max(height(root.left), height(root.right))
    balance = get_balance(root)

    if balance > 1 and key < root.left.key:
        return right_rotate(root), "LL"

    if balance < -1 and key > root.right.key:
        return left_rotate(root), "RR"

    if balance > 1 and key > root.left.key:
        root.left = left_rotate(root.left)
        return right_rotate(root), "LR"

    if balance < -1 and key < root.right.key:
        root.right = right_rotate(root.right)
        return left_rotate(root), "RL"

    return root, rotation


# Find Minimum Value Node
def min_value_node(node):
    current = node
    while current.left is not None:
        current = current.left
    return current


# Delete Operation
def delete(root, key):
    if root is None:
        return root, None

    if key < root.key:
        root.left, rotation = delete(root.left, key)

    elif key > root.key:
        root.right, rotation = delete(root.right, key)

    else:
        if root.left is None:
            return root.right, None

        elif root.right is None:
            return root.left, None

        temp = min_value_node(root.right)
        root.key = temp.key
        root.right, rotation = delete(root.right, temp.key)

    if root is None:
        return root, None

    root.height = 1 + max(height(root.left), height(root.right))
    balance = get_balance(root)

    # LL Case
    if balance > 1 and get_balance(root.left) >= 0:
        return right_rotate(root), "LL"

    # LR Case
    if balance > 1 and get_balance(root.left) < 0:
        root.left = left_rotate(root.left)
        return right_rotate(root), "LR"

    # RR Case
    if balance < -1 and get_balance(root.right) <= 0:
        return left_rotate(root), "RR"

    # RL Case
    if balance < -1 and get_balance(root.right) > 0:
        root.right = right_rotate(root.right)
        return left_rotate(root), "RL"

    return root, rotation


# Inorder Traversal
def inorder(root):
    if root:
        inorder(root.left)
        print(root.key, end=" ")
        inorder(root.right)


# Main Menu
root = None

while True:
    print("\n\n--- AVL TREE MENU ---")
    print("1. Insert")
    print("2. Delete")
    print("3. Display Inorder")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        key = int(input("Enter value to insert: "))
        root, rotation = insert(root, key)

        print("Inorder Traversal: ", end="")
        inorder(root)

        if rotation:
            print("\nRotation Applied:", rotation)
        else:
            print("\nRotation Applied: No rotation")

    elif choice == 2:
        key = int(input("Enter value to delete: "))

        if root is None:
            print("Tree is empty")
            continue

        root, rotation = delete(root, key)

        print("Inorder Traversal: ", end="")
        inorder(root)

        if rotation:
            print("\nRotation Applied:", rotation)
        else:
            print("\nRotation Applied: No rotation")

    elif choice == 3:
        print("Inorder Traversal: ", end="")
        inorder(root)
        print()

    elif choice == 4:
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice! Try Again.")
