"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""
from collections import defaultdict, deque
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        graph = {}
        q = deque([node])
        

        while q:
            node = q.popleft()
            graph[node.val] = []
            for n in node.neighbors:
                graph[node.val].append(n.val)

                if n.val not in graph:
                    q.append(n)

        nodes = [Node(i+1) for i in range(len(graph))]

        if len(nodes) > 0:
            for k,v in graph.items():
                for i in v:
                    nodes[k-1].neighbors.append(nodes[i-1])

        return nodes[0]