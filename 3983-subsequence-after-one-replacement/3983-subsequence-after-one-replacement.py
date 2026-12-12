class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        a = b = 0
        n = len(s)
        for c in t:
            if a < n and c == s[a]:
                a += 1
            a = max(a, b + 1)
            if b < n and c == s[b]:
                b += 1
            if a == n:
                return True
        return False