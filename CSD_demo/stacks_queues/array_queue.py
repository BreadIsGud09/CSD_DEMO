from typing import Generic, TypeVar, cast

from exceptions import Empty


T = TypeVar("T")


class ArrayQueue(Generic[T]):
    """Hàng đợi dùng mảng vòng - FIFO."""

    DEFAULT_CAPACITY = 10

    def __init__(self) -> None:
        self._data: list[T | None] = [None] * self.DEFAULT_CAPACITY
        self._size = 0
        self._front = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def first(self) -> T:
        """Lấy phần tử ở đầu hàng đợi mà không xóa."""
        if self.is_empty():
            raise Empty("Hàng đợi rỗng")
        return cast(T, self._data[self._front])

    def dequeue(self) -> T:
        """Xóa và trả về phần tử ở đầu hàng đợi."""
        if self.is_empty():
            raise Empty("Hàng đợi rỗng")

        answer = cast(T, self._data[self._front])
        self._data[self._front] = None
        self._front = (self._front + 1) % len(self._data)
        self._size -= 1
        return answer

    def enqueue(self, element: T) -> None:
        """Thêm phần tử vào cuối hàng đợi."""
        if self._size == len(self._data):
            self._resize(2 * len(self._data))
        available = (self._front + self._size) % len(self._data)
        self._data[available] = element
        self._size += 1

    def _resize(self, capacity: int) -> None:
        if capacity < self._size or capacity <= 0:
            raise ValueError("Sức chứa mới không hợp lệ")

        old = self._data
        self._data = [None] * capacity
        walk = self._front
        for index in range(self._size):
            self._data[index] = old[walk]
            walk = (walk + 1) % len(old)
        self._front = 0
