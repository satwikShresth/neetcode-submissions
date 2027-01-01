from collections import defaultdict, deque
class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        graph = defaultdict(dict)
        gg = [set() for _ in range(len(accounts))]

        
        for neIdx, nemail in enumerate(accounts):
            name = nemail[0]
            for i in range(1,len(nemail)):
                email = nemail[i]
                if nemail[i] not in graph[name]:
                    graph[name][email] = [neIdx]
                else:
                    graph[name][email].append(neIdx)

        for k1,v1 in graph.items():
            for k2,v2 in v1.items():
                idx = v2.pop()
                for i in v2:
                    gg[idx].add(i)
                    gg[i].add(idx)

        ans = []
        visited = [False] * len(accounts)
        q = deque()

        for start in range(len(accounts)):
            if visited[start]:
                continue
            
            q.append(start)
            emails = set()

            while q:
                idx = q.popleft()
                emails.update(accounts[idx][1:]) 
                for i in gg[idx]:
                    if not visited[i]:
                        visited[i] = True
                        q.append(i)
            ans.append([accounts[start][0]] + sorted(emails))

        return ans