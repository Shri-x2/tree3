class Tree:
    def __init__(self, root):
        self.root = root
        self.left = None
        self.right = None
        self.count = 0
count = 0
def in_order_traversal(root):
    global count
    if root.left:
        in_order_traversal(root.left)
    print(root.root, end=" ")
    count += 1
    if root.right:
        in_order_traversal(root.right)

def pre_order_traversal(root):
    print(root.root, end=" ")
    if root.left:
        pre_order_traversal(root.left)
    if root.right:
        pre_order_traversal(root.right)

def post_order_traversal(root):
    if root.left:
        post_order_traversal(root.left)
    if root.right:
        post_order_traversal(root.right)
    print(root.root, end=" ")

def insert(root, value):
    if root is None:
        return Tree(value)
    if value < root.root:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def search(root, value):
    if root.root == value:
        print("Target value found")    
        return True
    if value < root.root:
        if root.left is None:
            print("Target value not found")
            return False
        return search(root.left, value)
    else:
        if root.right is None:
            print("Target value not found")
            return False
        return search(root.right, value)

def find_successor(key):
    current = root
    successor = False
    while current is not None:
        if key < current.root:
            successor = current
            current = current.left
        else:
            current = current.right
    return successor.root if successor else None

def delete_node(root, value):
    if root is None:
        return root
    if value < root.root:
        root.left = delete_node(root.left, value)
    elif value > root.root:
        root.right = delete_node(root.right, value)
    else:
        if root.left is None:
            temp = root.right
            root = None
            return temp
        elif root.right is None:
            temp = root.left
            root = None
            return temp
        else:
            temp = find_successor(root.root)
            root.root = temp
            root.right = delete_node(root.right, temp)
    return root

root = Tree(10)
root.left = Tree(5)
root.right = Tree(15)
root.left.left = Tree(3)
root.left.right = Tree(7)
root.right.left = Tree(12)
root.right.right = Tree(18)
in_order_traversal(root)
print("\n", count)
pre_order_traversal(root)
print("\n")
post_order_traversal(root)
print("\n")
insert(root, 6)
print("After inserting 6:")
in_order_traversal(root)
delete_node(root, 15)
print("\nAfter deleting 15:")
in_order_traversal(root)
print(find_successor(root.root), "is the successor of 10")
if search(root, 7):
    print("Search successful")
else:
    print("Search unsuccessful")