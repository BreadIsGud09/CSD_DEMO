from exceptions import Empty

class _Node:
    __slots__ = '_element', '_next'
        
    def __init__(self, element, next_node):
            self._element = element
            self._next = next_node
            

class SinglyLinkedList:
    """Danh sách liên kết đơn."""
    
    def __init__(self):
        self._head : _Node | None = None
        self._size = 0
        
    def __len__(self):
        return self._size
        
    def is_empty(self):
        #Return a True if the list is empty, False otherwise
        return self._size == 0
        
    def add_first(self, e):
        """Thêm phần tử vào đầu danh sách."""
        self._head = _Node(e, self._head)
        self._size += 1
    
    def remove_first(self):
        """Xóa phần tử ở đầu danh sách."""
        if self.is_empty() or self._head is None:
            raise Empty("Danh sách rỗng")
        
        answer = self._head._element
        self._head = self._head._next
        self._size -= 1
        return answer
