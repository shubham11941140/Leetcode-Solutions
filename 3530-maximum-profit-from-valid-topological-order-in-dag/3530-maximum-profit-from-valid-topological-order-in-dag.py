class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= (1 << u)
        
        N = 1 << n
        dp = [-1] * N
        dp[0] = 0
        for mask in range(N):
            if dp[mask] == -1:
                continue
            pos = bin(mask).count('1') + 1
            for i in range(n):
                bit = 1 << i
                # Already selected?
                if mask & bit:
                    continue
                # Are all prerequisites selected?
                if (mask & pre[i]) != pre[i]:
                    continue
                new_mask = mask | bit
                profit = dp[mask] + score[i] * pos
                dp[new_mask] = max(dp[new_mask], profit)
        return dp[N - 1]