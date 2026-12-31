from collections import Counter

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks).values()
        most = max(counts)
        ties = list(counts).count(most)

        return max(len(tasks), (most - 1) * (n + 1) + ties)