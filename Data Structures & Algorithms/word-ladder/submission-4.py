from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wS = set(wordList)
        if endWord not in wS:
            return 0

        inclusiveWordList = [beginWord] + wordList
        graph = {k: [] for k in wordList if k != endWord}

        for o in inclusiveWordList:
            if endWord == o:
                continue

            nodes = []
            for t in wordList:
                if t == o:
                    continue

                var = 0
                for idx in range(len(t)):
                    if var > 1:
                        break

                    if o[idx] != t[idx]:
                        var += 1

                if var == 1:
                    nodes.append(t)

            graph[o] = nodes

        queue = deque([(beginWord, 1)])
        visited = {beginWord}

        while queue:
            word, depth = queue.popleft()

            if word == endWord:
                return depth

            for n in graph[word]:
                if n not in visited:
                    visited.add(n)
                    queue.append((n, depth + 1))

        return 0