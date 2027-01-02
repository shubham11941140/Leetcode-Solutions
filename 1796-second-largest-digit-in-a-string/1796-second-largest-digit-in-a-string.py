class Solution:
    def secondHighest(self, s: str) -> int:
           digits = {c for c in s if c.isdigit()}
           return -1 if len(digits) < 2 else int(heapq.nlargest(2, digits)[1])