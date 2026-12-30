"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""
from collections import defaultdict
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return head

        dt = defaultdict(lambda :Node(0))


        tail = head
        while tail:
            dt[tail].val = tail.val

            if tail.next:
                dt[tail].next = dt[tail.next]

            if tail.random:
                dt[tail].random = dt[tail.random]

            tail = tail.next

        return dt[head]