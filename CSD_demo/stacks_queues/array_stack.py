from typing import Generic, TypeVar

from exceptions import Empty


T = TypeVar("T")


class ArrayStack(Generic[T]):
    """Cấu trúc dữ liệu ngăn xếp dùng list của Python - LIFO."""

    def __init__(self) -> None:
        self._data: list[T] = []

    def __len__(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def push(self, element: T) -> None:
        """Thêm phần tử vào đỉnh ngăn xếp."""
        self._data.append(element)

    def top(self) -> T:
        """Lấy phần tử ở đỉnh mà không xóa."""
        if self.is_empty():
            raise Empty("Ngăn xếp rỗng")
        return self._data[-1]

    def pop(self) -> T:
        """Xóa và trả về phần tử ở đỉnh."""
        if self.is_empty():
            raise Empty("Ngăn xếp rỗng")
        return self._data.pop()
