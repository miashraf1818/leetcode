from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # end_len[i]: length of longest non-decreasing subarray ending at i
        end_len = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                end_len[i] = end_len[i - 1] + 1

        # start_len[i]: length of longest non-decreasing subarray starting at i
        start_len = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                start_len[i] = start_len[i + 1] + 1

        ans = max(end_len)
        if ans < n:
            ans += 1

        for i in range(n):
            left = end_len[i - 1] if i > 0 else 0
            right = start_len[i + 1] if i + 1 < n else 0

            if i > 0 and i + 1 < n and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left + 1 + right)
            else:
                ans = max(ans, left + 1, right + 1)

        return ans
