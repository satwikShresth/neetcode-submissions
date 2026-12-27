from collections import defaultdict

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        unvisited = set(wordList)
        if endWord not in unvisited:
            return 0

        unvisited.discard(beginWord)

        buckets = defaultdict(list)
        for word in unvisited:
            for i in range(len(word)):
                buckets[word[:i] + "*" + word[i+1:]].append(word)

        unvisited.discard(endWord)

        front = {beginWord}
        back = {endWord}
        depth = 1

        while front and back:
            # always expand the smaller side
            if len(front) > len(back):
                front, back = back, front

            depth += 1
            nextLevel = set()

            for word in front:
                for i in range(len(word)):
                    for t in buckets[word[:i] + "*" + word[i+1:]]:
                        if t in back:
                            return depth
                        if t in unvisited:
                            unvisited.remove(t)
                            nextLevel.add(t)

            front = nextLevel

        return 0