from collections import deque, defaultdict

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        unvisited = set(wordList)
        if endWord not in unvisited:
            return 0

        unvisited.discard(beginWord)

        # new: group words by wildcard pattern
        buckets = defaultdict(list)
        for word in unvisited:
            for i in range(len(word)):
                buckets[word[:i] + "*" + word[i+1:]].append(word)

        # changed: look up patterns instead of scanning every word
        def getNeighbors(o):
            nodes = []
            for i in range(len(o)):
                for t in buckets[o[:i] + "*" + o[i+1:]]:
                    if t in unvisited:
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