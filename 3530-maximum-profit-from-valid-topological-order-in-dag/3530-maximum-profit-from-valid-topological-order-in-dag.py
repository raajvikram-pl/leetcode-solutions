# Intuition: Since n <= 22, we can use bitmask DP over subsets of placed nodes where a node can be placed next only if all its prerequisites are already in the bitmask.
# Approach: Precompute each node's prerequisite bitmask, then perform bottom-up bitmask DP computing dp[mask | (1 << i)] = max(dp[mask | (1 << i)], dp[mask] + score[i] * pos) for every available node i whose prerequisites are satisfied.
# Time Complexity: O(n * 2^n)
# Space Complexity: O(2^n)

class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        if not edges:
            score.sort()
            return sum(val * (i + 1) for i, val in enumerate(score))

        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)

        total_masks = 1 << n
        dp = [-1] * total_masks
        dp[0] = 0

        for mask in range(total_masks):
            cur = dp[mask]
            if cur == -1:
                continue
            pos = mask.bit_count() + 1
            for i in range(n):
                if not (mask & (1 << i)) and (mask & prereq[i]) == prereq[i]:
                    nxt = mask | (1 << i)
                    val = cur + score[i] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val

        return dp[total_masks - 1]
        