from collections import deque

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        root = Node(node.val)
        q = deque([(node,root)])
        graph = {root.val: root}

        while q:
            curr,cl = q.popleft()

            for nei in curr.neighbors:
                neww = graph.get(nei.val)

                if not neww:
                    neww = Node(nei.val)
                    graph[nei.val] = neww
                    q.append((nei,neww))

                cl.neighbors.append(neww)

        return root