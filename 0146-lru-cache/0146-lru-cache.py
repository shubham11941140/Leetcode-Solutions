class LRUCache:

    def __init__(self, capacity: int):
        self.cache = OrderedDict() # key-value pairs
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        return self.cache.setdefault(key, self.cache.pop(key))

    def put(self, key: int, value: int) -> None:
        try:
            # key is already present
            self.cache.move_to_end(key)
            self.cache[key] = value
        except KeyError:
            # key is not present
            self.cache[key] = value
            # Say we are at capacity and need eviction
            if len(self.cache) > self.capacity:
                # Remove least recently used
                self.cache.popitem(last=False)


        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)