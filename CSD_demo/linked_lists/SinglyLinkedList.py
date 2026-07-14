from __future__ import annotations

from typing import Generic, TypeVar

from exceptions import Empty


T = TypeVar("T")


class _Node(Generic[T]):
    __slots__ = "_element", "_next"

    def __init__(self, element: T, next_node: _Node[T] | None) -> None:
        self._element = element
        self._next = next_node


class SinglyLinkedList(Generic[T]):
    """Danh sách liên kết đơn."""

    def __init__(self) -> None:
        self._head: _Node[T] | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def add_first(self, element: T) -> None:
        """Thêm phần tử vào đầu danh sách."""
        self._head = _Node(element, self._head)
        self._size += 1

    def remove_first(self) -> T:
        """Xóa và trả về phần tử ở đầu danh sách."""
        if self._head is None:
            raise Empty("Danh sách rỗng")

        answer = self._head._element
        self._head = self._head._next
        self._size -= 1
        return answer
