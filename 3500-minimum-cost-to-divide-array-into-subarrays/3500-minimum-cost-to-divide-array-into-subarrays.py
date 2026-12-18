from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]

        total_cost = pref_cost[n]
        inf = float("inf")
        dp = [inf] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            p_i = pref_nums[i]
            c_i = pref_cost[i]
            best = inf
            for j in range(i):
                c_j = pref_cost[j]
                val = dp[j] + p_i * (c_i - c_j) + k * (total_cost - c_j)
                if val < best:
                    best = val
            dp[i] = best

        return dp[n]
