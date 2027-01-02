from collections import defaultdict
class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        indexes = defaultdict(int)

        for idx,i in enumerate(order):
            indexes[i] = idx

        words.reverse()
        
        for w in range(1,len(words)):
            w1,w2 = words[w-1],words[w]

            w1Idx =w2Idx = 0
            while w1Idx < len(w1) and w2Idx < len(w2):
                if w1[w1Idx] == w2[w2Idx]:
                    w1Idx +=1
                    w2Idx +=1
                elif indexes[w1[w1Idx]] > indexes[w2[w2Idx]]:
                    break
                else:
                    return False

            if w1Idx == len(w1) and not w2Idx == len(w2):
                return False
                
        return True