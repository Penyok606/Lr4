# Визначення класу вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def inorderTraversal(root):
    result = []

    def inorder(node):
        if not node:
            return
        inorder(node.left)     # обхід лівого піддерева
        result.append(node.val)  # обробка поточного вузла
        inorder(node.right)    # обхід правого піддерева

    inorder(root)
    return result



root = TreeNode(1)
root.right = TreeNode(2)
root.right.left = TreeNode(3)

print(inorderTraversal(root))  # 👉 [1, 3, 2]
print(inorderTraversal(None))  # 👉 []
print(inorderTraversal(TreeNode(1)))  # 👉 [1]