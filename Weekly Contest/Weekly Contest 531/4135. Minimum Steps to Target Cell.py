"""
4135. Minimum Steps to Target Cell - Medium


You are given a 2D integer array grid of size m × n and an integer array target of length 2, where target = [tr, tc] represents the target cell.

Each cell (r, c) has four directions: Up, Down, Left, and Right. An open direction indicates a side of the cell through which movement is allowed, while a closed direction prevents movement. These directions are defined by a 4-bit integer mask grid[r][c], where a set bit indicates that the direction is open:

Bit Position  Value  Direction
0             1      Up
1             2      Right
2             4      Down
3             8      Left

You can move from a cell to an adjacent cell through an open direction. For any two adjacent cells, their shared side is either open in both cells or closed in both cells.

You can enter the grid only through a boundary cell that has an open direction pointing outside the grid. Entering the grid or moving between adjacent cells costs 1 step.

Return the minimum number of steps required to reach cell target, or -1 if it cannot be reached.



Example 1:

Input: grid = [[3,12,0],[0,3,8]], target = [1,2]

Output: 4

Explanation:

The open directions for relevant cells along the path are:

 - grid[0][0] = 3 (0011) -> Up, Right. Because row 0 is the top boundary, the Up direction points outside the grid, allowing an entrance here.

 - grid[0][1] = 12 (1100) -> Down, Left.

 - grid[1][1] = 3 (0011) -> Up, Right.

 - grid[1][2] = 8 (1000) -> Left.

The optimal path to reach target = [1, 2] is:

 1. Enter cell (0, 0) from outside through its Up opening (1 step).

 2. Move Right to cell (0, 1) (1 step).

 3. Move Down to cell (1, 1) (1 step).

 4. Move Right to cell (1, 2) (1 step).

Thus, the answer is 4.


Example 2:

Input: grid = [[6,12],[3,9]], target = [1,1]

Output: -1

Explanation:

The open directions for each cell are:

 - grid[0][0] = 6 (0110) -> Right, Down.

 - grid[0][1] = 12 (1100) -> Down, Left.

 - grid[1][0] = 3 (0011) -> Up, Right.

 - grid[1][1] = 9 (1001) -> Up, Left.

All open directions connect adjacent cells, and none point outside the grid. With no valid entrance, the target cell cannot be reached.


Example 3:

Input: grid = [[1]], target = [0,0]

Output: 1

Explanation:

Cell (0, 0) has value 1 (Up direction). Because row 0 is the top boundary, this direction points outside the grid. Entering directly into this cell reaches the target in 1 step.



Constraints:

1 <= m == grid.length, n == grid[i].length <= 1000
1 <= m * n <= 10^5
0 <= grid[r][c] <= 15
target = [tr, tc]
0 <= tr < m
0 <= tc < n
For any two adjacent cells, their shared side is either open in both cells or closed in both cells.
"""


dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]


class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        n, m = len(grid), len(grid[0])

        vis = [[False] * m for _ in range(n)]
        cur = []
        for i, row in enumerate(grid):
            for j, mask in enumerate(row):
                if (i == 0     and mask & 1 or
                    j == m - 1 and mask & 2 or
                    i == n - 1 and mask & 4 or
                    j == 0     and mask & 8):
                    cur.append((i, j))
                    vis[i][j] = True

        tx, ty = target
        ans = 1
        while cur:
            nxt = []
            for i, j in cur:
                if i == tx and j == ty:
                    return ans
                for d, (dx, dy) in enumerate(dirs):
                    x, y = i + dx, j + dy
                    if grid[i][j] >> d & 1 and 0 <= x < n and 0 <= y < m and not vis[x][y]:
                        nxt.append((x, y))
                        vis[x][y] = True
            cur = nxt
            ans += 1

        return -1


if __name__ == "__main__":
    sol = Solution()

    # Example 1
    print(sol.minStepsToTarget([[3, 12, 0], [0, 3, 8]], [1, 2]))  # 4

    # Example 2
    print(sol.minStepsToTarget([[6, 12], [3, 9]], [1, 1]))  # -1

    # Example 3
    print(sol.minStepsToTarget([[1]], [0, 0]))  # 1
