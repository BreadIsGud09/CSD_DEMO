from __future__ import annotations

from typing import Generic, TypeVar, cast


T = TypeVar("T")


class _Node(Generic[T]):
    __slots__ = "_element", "_prev", "_next"

    def __init__(
        self,
        element: T | None,
        prev: _Node[T] | None,
        next_node: _Node[T] | None,
    ) -> None:
        self._element: T | None = element
        self._prev: _Node[T] | None = prev
        self._next: _Node[T] | None = next_node


class _DoublyLinkedBase(Generic[T]):
    """Lớp cơ sở cho danh sách liên kết đôi dùng sentinel."""

    def __init__(self) -> None:
        self._header: _Node[T] = _Node(None, None, None)
        self._trailer: _Node[T] = _Node(None, self._header, None)
        self._header._next = self._trailer
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    # Chèn vào giữa hai node biết trước - O(1)
    def _insert_between(
        self,
        element: T,
        predecessor: _Node[T],
        successor: _Node[T],
    ) -> _Node[T]:
        if (
            predecessor._next is not successor
            or successor._prev is not predecessor
        ):
            raise ValueError("Hai node không liền kề trong danh sách")

        newest = _Node(element, predecessor, successor)
        predecessor._next = newest
        successor._prev = newest
        self._size += 1
        return newest

    # Xóa một node biết trước - O(1)
    def _delete_node(self, node: _Node[T]) -> T:
        if node is self._header or node is self._trailer:
            raise ValueError("Không thể xóa header hoặc trailer")

        predecessor = node._prev
        successor = node._next
        if predecessor is None or successor is None:
            raise ValueError("Node không được liên kết với danh sách")
        if (
            predecessor._next is not node
            or successor._prev is not node
        ):
            raise ValueError("Liên kết của node không hợp lệ")

        predecessor._next = successor
        successor._prev = predecessor
        self._size -= 1

        # Node dữ liệu luôn chứa T; chỉ hai sentinel mới chứa None.
        element = cast(T, node._element)
        node._prev = None
        node._next = None
        node._element = None
        return element
