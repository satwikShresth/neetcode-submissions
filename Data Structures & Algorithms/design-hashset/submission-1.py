class MyHashSet:

    def __init__(self):
        self.buckets = 10
        self. dt =[[] for _ in range(self.buckets)]

        

    def add(self, key: int) -> None:
        if not self.contains(key):
            self.dt[key % self.buckets].append(key)
        

    def remove(self, key: int) -> None:
        if self.contains(key):
            self.dt[key % self.buckets].remove(key)
        

    def contains(self, key: int) -> bool:
        return key in self.dt[key % self.buckets]
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)