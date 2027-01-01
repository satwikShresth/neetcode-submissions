from collections import defaultdict, deque
class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        graph = defaultdict(dict)
        email_to_accounts = defaultdict(list)
        for idx, account in enumerate(accounts):
            for email in account[1:]:
                email_to_accounts[email].append(idx)
        
        graph = [set() for _ in accounts]
        for first, *rest in email_to_accounts.values():
            for other in rest:
                graph[first].add(other)
                graph[other].add(first)


        ans = []
        visited = [False] * len(accounts)

        for start in range(len(accounts)):
            if visited[start]:
                continue
            visited[start] = True
            q = deque([start])
            emails = set()

            while q:
                idx = q.popleft()
                emails.update(accounts[idx][1:]) 
                for i in graph[idx]:
                    if not visited[i]:
                        visited[i] = True
                        q.append(i)
                        
            ans.append([accounts[start][0]] + sorted(emails))

        return ans