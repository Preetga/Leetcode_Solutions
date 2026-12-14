class Solution(object):
    def countPyramids(self, grid):
        def count_upright(g):
            m, n = len(g), len(g[0])
            # Make a copy so we don't overwrite the original grid
            dp = [row[:] for row in g]
            total = 0

            # Go from second-to-last row up to row 0
            for r in range(m - 2, -1, -1):
                # Skip first and last columns (tips can't sit on the edge)
                for c in range(1, n - 1):
                    if dp[r][c] == 1:
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )
                        total += dp[r][c] - 1
            return total

        # Count upright pyramids + upside-down pyramids
        return count_upright(grid) + count_upright(grid[::-1])
