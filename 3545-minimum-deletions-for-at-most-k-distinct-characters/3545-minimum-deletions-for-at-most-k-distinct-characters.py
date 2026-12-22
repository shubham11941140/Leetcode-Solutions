class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        ctr = Counter(s)
        return sum(nsmallest(len(ctr) - k, ctr.values()))