
# PROGRAM TO FIND HEIGHT OF BINARY TREE AND BST

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Function to find height of a tree
def height(root):
    if root is None:
        return -1

    left_height = height(root.left)
    right_height = height(root.right)

    return 1 + max(left_height, right_height)


# Function to insert nodes into BST
def insert(root, data):
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)

    elif data > root.data:
        root.right = insert(root.right, data)

    return root


# Function to display inorder traversal
def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


# MAIN PROGRAM

# Creating Binary Tree
bt = Node(10)
bt.left = Node(20)
bt.right = Node(30)
bt.left.left = Node(40)
bt.left.right = Node(50)
bt.right.right = Node(60)

print("BINARY TREE")
print("Inorder Traversal:", end=" ")
inorder(bt)

print("\nHeight of Binary Tree:", height(bt))


# Creating Binary Search Tree
bst = None

values = [50, 30, 70, 20, 40, 60, 80]

for value in values:
    bst = insert(bst, value)

print("\n\nBINARY SEARCH TREE")
print("Inorder Traversal:", end=" ")
inorder(bst)

print("\nHeight of Binary Search Tree:", height(bst))
