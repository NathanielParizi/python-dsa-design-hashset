class Table:
    """Resolve hash collisions by separate chaining in a fixed number of buckets."""
    def __init__(self, buckets=64):
        if buckets < 1:
            raise ValueError("expected positive bucket count")
        self.buckets = [[] for _ in range(buckets)]

    def _bucket(self, key):
        return self.buckets[hash(key) % len(self.buckets)]

    def add(self, key):
        bucket = self._bucket(key)
        if key not in bucket:
            bucket.append(key)

    def contains(self, key):
        return key in self._bucket(key)

    def remove(self, key):
        bucket = self._bucket(key)
        for index, item in enumerate(bucket):
            if item == key:
                bucket.pop(index)
                return True
        return False
