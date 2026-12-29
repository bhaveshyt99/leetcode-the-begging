class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= (1 << u)

        total_masks = 1 << n
        dp = [-1] * total_masks
        dp[0] = 0

        for mask in range(total_masks):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1
            for v in range(n):
                # Skip if node v is already placed
                if (mask >> v) & 1:
                    continue
                # Check if all prerequisites of v are already placed
                if (mask & pre[v]) == pre[v]:
                    new_mask = mask | (1 << v)
                    profit = dp[mask] + pos * score[v]
                    if profit > dp[new_mask]:
                        dp[new_mask] = profit

        return dp[-1]
        