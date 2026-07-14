from typing import Generic, TypeVar


K = TypeVar("K")
V = TypeVar("V")


class HashMap(Generic[K, V]):
    """Bảng băm dùng chaining để xử lý va chạm."""

    def __init__(self, capacity: int = 11) -> None:
        if capacity <= 0:
            raise ValueError("Capacity phải lớn hơn 0")
        self._table: list[list[tuple[K, V]]] = [
            [] for _ in range(capacity)
        ]
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def _hash_function(self, key: K) -> int:
        return hash(key) % len(self._table)

    def __setitem__(self, key: K, value: V) -> None:
        bucket = self._hash_function(key)
        for index, (stored_key, _) in enumerate(self._table[bucket]):
            if key == stored_key:
                self._table[bucket][index] = (key, value)
                return
        self._table[bucket].append((key, value))
        self._size += 1

    def __getitem__(self, key: K) -> V:
        bucket = self._hash_function(key)
        for stored_key, value in self._table[bucket]:
            if key == stored_key:
                return value
        raise KeyError(f"Không tìm thấy Key: {key}")
