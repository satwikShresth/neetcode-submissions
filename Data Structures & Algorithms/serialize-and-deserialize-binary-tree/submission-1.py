from collections import deque

class Codec:

    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""

        q = deque([root])
        ret = str(root.val)
        while q:
            node = q.popleft()
            ret += f"#{node.val}@"

            if node.left:
                q.append(node.left)
                ret += str(node.left.val)

            ret += ","          # was "-", which clashed with negatives

            if node.right:
                q.append(node.right)
                ret += str(node.right.val)

        return ret

    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None

        chunks = deque(data.split("#"))
        root = TreeNode(int(chunks.popleft()))
        nodes = deque([root])   # nodes waiting for their children

        while chunks:
            node = nodes.popleft()
            _, children = chunks.popleft().split("@")
            left, right = children.split(",")

            if left:
                node.left = TreeNode(int(left))
                nodes.append(node.left)
            if right:
                node.right = TreeNode(int(right))
                nodes.append(node.right)

        return root