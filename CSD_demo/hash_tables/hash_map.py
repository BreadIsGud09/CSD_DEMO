class HashMap:
    """Bảng băm (Hash Table) sử dụng cơ chế Chaining (Băm mở) để xử lý va chạm."""
    
    def __init__(self, capacity=11):
        self._table = [[] for _ in range(capacity)]
        self._size = 0
        
    def _hash_function(self, key):
        return hash(key) % len(self._table)
        
    def __setitem__(self, key, value):
        bucket = self._hash_function(key)
        for i, kv in enumerate(self._table[bucket]):
            k, v = kv
            if key == k:
                self._table[bucket][i] = (key, value) # Cập nhật
                return
        self._table[bucket].append((key, value))
        self._size += 1
        
    def __getitem__(self, key):
        bucket = self._hash_function(key)
        for k, v in self._table[bucket]:
            if key == k:
                return v
        raise KeyError(f'Không tìm thấy Key: {key}')
