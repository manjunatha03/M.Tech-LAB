
# FIBONACCI HEAP IMPLEMENTATION IN PYTHON

class Node:
    def __init__(self, key):
        self.key = key
        self.degree = 0
        self.mark = False
        self.parent = None
        self.child = None
        self.left = self
        self.right = self


class FibonacciHeap:

    def __init__(self):
        self.minimum = None
        self.total_nodes = 0

    # --------------------------------
    # Circular doubly linked list
    # --------------------------------

    def iterate(self, start):
        if start is None:
            return

        current = start
        while True:
            yield current
            current = current.right
            if current == start:
                break

    def insert_after(self, a, x):
        x.left = a
        x.right = a.right
        a.right.left = x
        a.right = x

    def remove_node(self, x):
        if x.right == x:
            return

        x.left.right = x.right
        x.right.left = x.left
        x.left = x
        x.right = x

    # --------------------------------
    # Insert operation
    # --------------------------------

    def insert(self, key):
        x = Node(key)

        if self.minimum is None:
            self.minimum = x
        else:
            self.insert_after(self.minimum, x)

            if x.key < self.minimum.key:
                self.minimum = x

        self.total_nodes += 1
        print("Inserted:", key)

    # --------------------------------
    # Find minimum
    # --------------------------------

    def find_min(self):
        if self.minimum is None:
            print("Heap is empty!")
        else:
            print("Minimum element:", self.minimum.key)

    # --------------------------------
    # Link two trees
    # --------------------------------

    def link(self, y, x):
        # Make y a child of x
        y.parent = x
        y.mark = False

        if x.child is None:
            x.child = y
        else:
            self.insert_after(x.child, y)

        x.degree += 1

    # --------------------------------
    # Consolidate operation
    # --------------------------------

    def consolidate(self):

        roots = list(self.iterate(self.minimum))
        self.minimum = None

        degree_table = {}

        for w in roots:
            w.left = w
            w.right = w

            x = w
            d = x.degree

            while d in degree_table:

                y = degree_table.pop(d)

                if x.key > y.key:
                    x, y = y, x

                self.link(y, x)
                d = x.degree

            degree_table[d] = x

        for x in degree_table.values():

            if self.minimum is None:
                self.minimum = x
            else:
                self.insert_after(self.minimum, x)

                if x.key < self.minimum.key:
                    self.minimum = x

    # --------------------------------
    # Extract minimum
    # --------------------------------

    def extract_min(self):

        z = self.minimum

        if z is None:
            print("Heap is empty!")
            return None

        # Move all children to root list
        if z.child is not None:

            children = list(self.iterate(z.child))

            for x in children:
                self.remove_node(x)
                x.parent = None
                x.mark = False
                self.insert_after(z, x)

            z.child = None
            z.degree = 0

        # Remove minimum node
        if z.right == z:
            self.minimum = None
        else:
            next_root = z.right
            self.remove_node(z)
            self.minimum = next_root
            self.consolidate()

        if self.minimum is None:
            # z was the only root
            pass

        self.total_nodes -= 1

        print("Extracted minimum:", z.key)
        return z.key

    # --------------------------------
    # Cut operation
    # --------------------------------

    def cut(self, x, y):

        if y.child == x:
            if x.right == x:
                y.child = None
            else:
                y.child = x.right

        self.remove_node(x)
        y.degree -= 1

        x.parent = None
        x.mark = False

        self.insert_after(self.minimum, x)

    # --------------------------------
    # Cascading cut
    # --------------------------------

    def cascading_cut(self, y):

        z = y.parent

        if z is not None:

            if not y.mark:
                y.mark = True

            else:
                self.cut(y, z)
                self.cascading_cut(z)

    # --------------------------------
    # Search for a node
    # --------------------------------

    def search(self, key):

        if self.minimum is None:
            return None

        stack = list(self.iterate(self.minimum))

        while stack:

            x = stack.pop()

            if x.key == key:
                return x

            if x.child is not None:
                stack.extend(self.iterate(x.child))

        return None

    # --------------------------------
    # Decrease key
    # --------------------------------

    def decrease_key(self, old_key, new_key):

        x = self.search(old_key)

        if x is None:
            print("Element not found!")
            return

        if new_key >= old_key:
            print("New key must be smaller!")
            return

        x.key = new_key
        y = x.parent

        if y is not None and x.key < y.key:
            self.cut(x, y)
            self.cascading_cut(y)

        if x.key < self.minimum.key:
            self.minimum = x

        print("Key decreased successfully!")

    # --------------------------------
    # Merge two Fibonacci heaps
    # --------------------------------

    def merge(self, other):

        if other.minimum is None:
            return

        if self.minimum is None:
            self.minimum = other.minimum

        else:
            a = self.minimum
            b = other.minimum

            # Join two circular root lists
            a_right = a.right
            b_left = b.left

            a.right = b
            b.left = a

            b_left.right = a_right
            a_right.left = b_left

            if b.key < a.key:
                self.minimum = b

        self.total_nodes += other.total_nodes

        other.minimum = None
        other.total_nodes = 0

        print("Heaps merged successfully!")

    # --------------------------------
    # Display heap
    # --------------------------------

    def display_tree(self, node, level=0):

        if node is None:
            return

        for x in self.iterate(node):

            print("  " * level + str(x.key))

            if x.child is not None:
                self.display_tree(x.child, level + 1)

    def display(self):

        if self.minimum is None:
            print("Heap is empty!")
            return

        print("\nFibonacci Heap:")
        print("Root list:")

        for x in self.iterate(self.minimum):
            print(x.key, end=" ")

        print("\n\nTree structure:")

        self.display_tree(self.minimum)

        print("\nMinimum:", self.minimum.key)
        print("Total nodes:", self.total_nodes)


# ====================================
# MENU-DRIVEN MAIN PROGRAM
# ====================================

heap = FibonacciHeap()

while True:

    print("\n===== FIBONACCI HEAP MENU =====")
    print("1. Insert")
    print("2. Find Minimum")
    print("3. Extract Minimum")
    print("4. Decrease Key")
    print("5. Merge Two Heaps")
    print("6. Display Heap")
    print("7. Exit")

    choice = input("Enter your choice: ")

    try:

        if choice == '1':

            key = int(input("Enter element: "))
            heap.insert(key)

        elif choice == '2':

            heap.find_min()

        elif choice == '3':

            heap.extract_min()

        elif choice == '4':

            old = int(input("Enter existing key: "))
            new = int(input("Enter new smaller key: "))

            heap.decrease_key(old, new)

        elif choice == '5':

            other = FibonacciHeap()

            n = int(input("How many elements in second heap? "))

            for i in range(n):
                value = int(input("Enter element: "))
                other.insert(value)

            heap.merge(other)

        elif choice == '6':

            heap.display()

        elif choice == '7':

            print("Program terminated.")
            break

        else:

            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid integer!")
