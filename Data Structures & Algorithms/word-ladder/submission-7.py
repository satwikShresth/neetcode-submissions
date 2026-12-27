from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        unvisited = set(wordList)
        if endWord not in unvisited:
            return 0

        unvisited.discard(beginWord)

        def getNeighbors(o):
            nodes = []
            for t in unvisited:
                var = 0
                for idx in range(len(t)):
                    if o[idx] != t[idx]:
                        var += 1
                        if var > 1:
                            break

                if var == 1:
                    nodes.append(t)
            return nodes

        queue = deque([(beginWord, 1)])

        while queue:
            word, depth = queue.popleft()

            if word == endWord:
                return depth

            for n in getNeighbors(word):
                unvisited.remove(n)
                queue.append((n, depth + 1))

        return 0