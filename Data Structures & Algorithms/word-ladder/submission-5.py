from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wS = set(wordList)
        if endWord not in wS:
            return 0

        def getNeighbors(word):
            nodes = []
            for i in range(len(word)):
                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c == word[i]:
                        continue

                    newWord = word[:i] + c + word[i+1:]
                    if newWord in wS:
                        nodes.append(newWord)
            return nodes

        queue = deque([(beginWord, 1)])
        visited = {beginWord}

        while queue:
            word, depth = queue.popleft()

            if word == endWord:
                return depth

            for n in getNeighbors(word):
                if n not in visited:
                    visited.add(n)
                    queue.append((n, depth + 1))

        return 0