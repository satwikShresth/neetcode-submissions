from collections import defaultdict, deque
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = defaultdict(dict)

        for i in range(len(values)):
            a,b = equations[i]
            val = values[i]

            
            graph[a][b] = val
            graph[b][a] = 1/val
        
        answer = [-1.0] * len(queries)
        for idx,query in enumerate(queries):
            a,b = query
            q = deque([(a,1)] if a in graph else [])
            visited = set([a])

            while q:
                node = q.popleft()
                n_val,result = node

                if n_val == b:
                    answer[idx] = result
                    break

                for nei_node in graph[n_val].items():
                    nval,op = nei_node

                    if nval not in visited:
                        visited.add(nval)
                        q.append((nval,op *result))

        return answer