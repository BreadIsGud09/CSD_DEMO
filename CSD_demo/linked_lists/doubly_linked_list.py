class _Node:
        __slots__ = '_element', '_prev', '_next'

        def __init__(self, element, prev, next_node):
            self._element = element
            self._prev : _Node  = prev
            self._next : _Node = next_node
            
class _DoublyLinkedBase:
    """Lớp cơ sở cho Danh sách liên kết đôi."""
    
    def __init__(self):
        self._header = _Node(None, None, None)
        self._trailer = _Node(None, None, None)
        self._header._next = self._trailer
        self._trailer._prev = self._header
        self._size = 0
        
    def __len__(self):
        return self._size
        
    def is_empty(self):
        return self._size == 0
    
    #Insert vào giữa hai node biết trước
    #Time complexity O(1)
    def _insert_between(self, e, predecessor, successor):
        newest = _Node(e, predecessor, successor) #Khởi  tạo một node
        predecessor._next = newest # Liên kết node mới với predecessor và successor
        successor._prev = newest
        self._size += 1
        return newest
    
    #Xóa một node biết trước
    #Time complexity O(1)
    def _delete_node(self, node : _Node):
        #Liên kết lại predecessor và successor, bỏ qua node cần xóa
        if node is self._header or node is self._trailer:
            raise ValueError("Không thể xóa header hoặc trailer")
        if not isinstance(node, _Node):
            raise TypeError("node phải là một instance của _Node")
        
        predecessor : _Node = node._prev
        successor : _Node = node._next
        
        #Nối predecessor và successor
        predecessor._next = successor
        successor._prev = predecessor
        self._size -= 1

        #Xóa tham chiếu đến node đã xóa
        element = node._element
        node._prev = node._next = node._element = None
        return element

        
