from collections import deque


class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.nxt = None
        self.before = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.mapp = {}
        self.q_head = self.q_tail = None

    def push(self, node: Node):
        if self.q_head != None:
            node.nxt = self.q_head
            self.q_head.before = node
        else:
            self.q_tail = node

        self.q_head = node

    def update(self, node:Node):
        if node == self.q_head:
            return
        if node == self.q_tail:
            self.q_tail = node.before
        else:
            nxt = node.nxt
            before = node.before
            before.nxt = nxt
            nxt.before = before

        node.before = None
        node.nxt = self.q_head
        self.q_head.before = node
        self.q_head = node

    def pop_tail(self):
        if not self.q_tail:
            return

        before = self.q_tail.before
        old = self.q_tail
        self.q_tail = before
        return old

    def pop_head(self):
        if not self.q_head:
            return

        nxt = self.q_head.nxt
        old = self.q_head
        self.q_head = nxt
        return old

    def get(self, key: int) -> int:
        node = self.mapp.get(key,None)
        if not node:
            return -1
        self.update(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.mapp:
            node = self.mapp[key]
            node.val = value
            self.update(node)
            return

        if len(self.mapp) >= self.capacity:
            old = self.pop_tail()
            del self.mapp[old.key]

        node = Node(key=key, val=value)
        self.mapp[key] = node
        self.push(node)