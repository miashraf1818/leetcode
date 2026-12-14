from typing import List


class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        dp_down = [[0] * n for _ in range(m)]
        ans = 0
        for r in range(m - 1, -1, -1):
            for c in range(n):
                if grid[r][c] == 1:
                    if r + 1 < m and 0 < c < n - 1:
                        dp_down[r][c] = 1 + min(
                            dp_down[r + 1][c - 1],
                            dp_down[r + 1][c],
                            dp_down[r + 1][c + 1],
                        )
                    else:
                        dp_down[r][c] = 1
                    if dp_down[r][c] > 1:
                        ans += dp_down[r][c] - 1

        dp_up = [[0] * n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    if r - 1 >= 0 and 0 < c < n - 1:
                        dp_up[r][c] = 1 + min(
                            dp_up[r - 1][c - 1],
                            dp_up[r - 1][c],
                            dp_up[r - 1][c + 1],
                        )
                    else:
                        dp_up[r][c] = 1
                    if dp_up[r][c] > 1:
                        ans += dp_up[r][c] - 1

        return ans