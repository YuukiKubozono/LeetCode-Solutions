from collections import deque
class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: list[str]) -> int:
        if endGene not in bank:
            return -1
        n = len(endGene)
        seen = {startGene}
        q = deque([(startGene, 0)])

        while q:
            gene, moves = q.popleft()
            for cand in bank:
                diff = 0 
                for i in range(n):
                    if gene[i] != cand[i]:
                        diff += 1
                if diff != 1:
                    continue
                if cand == endGene:
                    return moves + 1
                if cand in seen:
                    continue
                seen.add(cand)
                q.append((cand, moves + 1))
        return -1