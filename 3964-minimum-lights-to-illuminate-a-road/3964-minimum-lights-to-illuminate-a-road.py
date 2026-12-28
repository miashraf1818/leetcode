from typing import List


class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        work_reach = [-1] * n
        for i, v in enumerate(lights):
            if v > 0:
                l = i - v if i - v > 0 else 0
                r = i + v if i + v < n - 1 else n - 1
                if r > work_reach[l]:
                    work_reach[l] = r

        for i in range(1, n):
            if work_reach[i - 1] >= i and work_reach[i - 1] > work_reach[i]:
                work_reach[i] = work_reach[i - 1]

        ans = 0
        covered = 0
        while covered < n:
            if work_reach[covered] >= covered:
                covered = work_reach[covered] + 1
            else:
                ans += 1
                j = covered + 1 if covered + 1 < n else n - 1
                covered = j + 2 if j + 2 < n else n

        return ans
