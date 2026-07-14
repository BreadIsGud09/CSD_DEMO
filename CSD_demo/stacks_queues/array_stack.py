from exceptions import Empty


class ArrayStack:
    """Cấu trúc dữ liệu Ngăn xếp (Stack) sử dụng List của Python - LIFO."""
    
    def __init__(self):
        self._data = []
        
    def __len__(self):
        return len(self._data)
        
    def is_empty(self):
        return len(self._data) == 0
        
    def push(self, e):
        """Thêm phần tử vào đỉnh ngăn xếp."""
        self._data.append(e)
        
    def top(self):
        """Lấy giá trị phần tử ở đỉnh ngăn xếp mà không xóa."""
        if self.is_empty():
            raise Empty("Ngăn xếp rỗng")
        return self._data[-1]
        
    def pop(self):
        """Xóa và trả về phần tử ở đỉnh ngăn xếp."""
        if self.is_empty():
            raise Empty("Ngăn xếp rỗng")
        return self._data.pop()
