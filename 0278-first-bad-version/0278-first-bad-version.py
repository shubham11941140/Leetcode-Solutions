# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # The isBadVersion API is already defined.
        a = 1
        b = n
        while a < b:
            mid = a + (b - a) // 2
            if isBadVersion(mid):
                b = mid
            else:
                a = mid + 1
        return a