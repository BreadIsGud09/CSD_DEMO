
class BSTNode:
    def __init__(self, key: int) -> None:
        self.key = key
        self.left: BSTNode | None = None
        self.right: BSTNode | None = None


class BinarySearchTree:
    """Cây nhị phân tìm kiếm chứa khóa số nguyên."""

    def __init__(self) -> None:
        self.root: BSTNode | None = None

    def insert(self, key: int) -> None:
        if self.root is None:
            self.root = BSTNode(key)
        else:
            self._insert(self.root, key)

    def _insert(self, node: BSTNode, key: int) -> None:
        if key < node.key:
            if node.left is None:
                node.left = BSTNode(key)
            else:
                self._insert(node.left, key)
        elif key > node.key:
            if node.right is None:
                node.right = BSTNode(key)
            else:
                self._insert(node.right, key)

    def search(self, key: int) -> bool:
        return self._search(self.root, key) #Start with the root node

    def _search(self, node: BSTNode | None, key: int) -> bool:
        if node is None:
            return False
        if node.key == key:
            return True
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def delete(self, key: int) -> None:
        pass

    def preorder_traversal(
        self,
        node: BSTNode | None,
        result: list[int] | None = None,
    ) -> list[int]:
        #Pre order traversal (Root - Left - Right)
        if result is None:
            result = []
        if node is not None:
            result.append(node.key)
            self.preorder_traversal(node.left, result) # Travel left subtree
            self.preorder_traversal(node.right, result) # Travel right subtree
        return result

    def postorder_traversal(
        self,
        node: BSTNode | None,
        result: list[int] | None = None,
    ) -> list[int]:
        #Post order traversal (Left - Right - Root)
        if result is None:
            result = []
        if node is not None:
            self.postorder_traversal(node.left, result) # Travel left subtree
            self.postorder_traversal(node.right, result) # Travel right subtree
            result.append(node.key) # Visit root
        return result

    def inorder_traversal(
        self,
        node: BSTNode | None,
        result: list[int] | None = None,
    ) -> list[int]:
        #Inorder traversal (Left - Root - Right)
        if result is None:
            result = []
        if node is not None:
            self.inorder_traversal(node.left, result)
            result.append(node.key)
            self.inorder_traversal(node.right, result)
        return result
