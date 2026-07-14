from __future__ import annotations


class AVLNode:
    def __init__(self, key: int) -> None:
        self.key = key
        self.left: AVLNode | None = None
        self.right: AVLNode | None = None
        self.height = 1


class AVLTree:
    """Cây AVL tự cân bằng chứa khóa số nguyên."""

    def get_height(self, node: AVLNode | None) -> int:
        return 0 if node is None else node.height

    def get_balance(self, node: AVLNode | None) -> int:
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def right_rotate(self, root: AVLNode) -> AVLNode:
        new_root = root.left
        if new_root is None:
            raise ValueError("Không thể xoay phải khi không có node trái")

        transferred_subtree = new_root.right
        new_root.right = root
        root.left = transferred_subtree
        root.height = 1 + max(
            self.get_height(root.left),
            self.get_height(root.right),
        )
        new_root.height = 1 + max(
            self.get_height(new_root.left),
            self.get_height(new_root.right),
        )
        return new_root

    def left_rotate(self, root: AVLNode) -> AVLNode:
        new_root = root.right
        if new_root is None:
            raise ValueError("Không thể xoay trái khi không có node phải")

        transferred_subtree = new_root.left
        new_root.left = root
        root.right = transferred_subtree
        root.height = 1 + max(
            self.get_height(root.left),
            self.get_height(root.right),
        )
        new_root.height = 1 + max(
            self.get_height(new_root.left),
            self.get_height(new_root.right),
        )
        return new_root

    def insert(self, root: AVLNode | None, key: int) -> AVLNode:
        if root is None:
            return AVLNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        else:
            # Không chèn khóa trùng, giống BinarySearchTree.
            return root

        root.height = 1 + max(
            self.get_height(root.left),
            self.get_height(root.right),
        )
        balance = self.get_balance(root)

        if balance > 1:
            left = root.left
            if left is None:
                raise RuntimeError("Cây AVL có trạng thái cân bằng không hợp lệ")
            if key < left.key:
                return self.right_rotate(root)
            root.left = self.left_rotate(left)
            return self.right_rotate(root)

        if balance < -1:
            right = root.right
            if right is None:
                raise RuntimeError("Cây AVL có trạng thái cân bằng không hợp lệ")
            if key > right.key:
                return self.left_rotate(root)
            root.right = self.right_rotate(right)
            return self.left_rotate(root)

        return root
