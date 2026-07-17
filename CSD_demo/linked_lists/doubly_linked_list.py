class _Node:
    def __init__(self, element=None, prev=None, next_node=None):
        self._element = element
        self._prev = prev
        self._next = next_node


class _DoublyLinkedBase:
    def __init__(self):
        # Create sentinel nodes
        self._header = _Node()
        self._trailer = _Node()

        # Connect header and trailer
        self._header._next = self._trailer
        self._trailer._prev = self._header

        self._size = 0

    def __len__(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    # Insert a new node between two known nodes
    # Time complexity: O(1)
    def _insert_between(self, element, predecessor, successor):
        newest = _Node(
            element=element,
            prev=predecessor,
            next_node=successor
        )

        predecessor._next = newest
        successor._prev = newest

        self._size += 1
        return newest

    # Delete a known node
    # Time complexity: O(1)
    def _delete_node(self, node):
        if not isinstance(node, _Node):
            raise TypeError("node phải là một instance của _Node")

        if node is self._header or node is self._trailer:
            raise ValueError("Không thể xóa header hoặc trailer")

        predecessor = node._prev
        successor = node._next

        # A detached node cannot be deleted again
        if predecessor is None or successor is None:
            raise ValueError("Node không nằm trong linked list")

        # Connect the surrounding nodes
        predecessor._next = successor
        successor._prev = predecessor

        self._size -= 1

        element = node._element

        # Mark the removed node as detached
        node._element = None
        node._prev = None
        node._next = None

        return element