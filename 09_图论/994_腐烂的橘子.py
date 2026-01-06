# -*- coding: utf-8 -*-
"""
LeetCode 994. 腐烂的橘子

题目链接: https://leetcode.cn/problems/rotting-oranges/

难度: 中等
标签: 广度优先搜索, 数组, 矩阵

题目描述:
在给定的 m x n 网格 grid 中，每个单元格可以有以下三个值之一：

- 值 0 代表空单元格；
- 值 1 代表新鲜橘子；
- 值 2 代表腐烂的橘子。

每分钟，腐烂的橘子 周围 4 个方向上相邻 的新鲜橘子都会腐烂。

返回 直到单元格中没有新鲜橘子为止所必须经过的最小分钟数。如果不可能，返回 -1 。

示例 1:
输入: grid = [[2,1,1],[1,1,0],[0,1,1]]
输出: 4

示例 2:
输入: grid = [[2,1,1],[0,1,1],[1,0,1]]
输出: -1
解释: 左下角的橘子（第 2 行， 0 列）永远不会腐烂，因为腐烂只会发生在 4 个正向上。

示例 3:
输入: grid = [[0,2]]
输出: 0
解释: 因为 0 分钟时已经没有新鲜橘子了，所以答案就是 0 。

提示:
- m == grid.length
- n == grid[i].length
- 1 <= m, n <= 10
- grid[i][j] 仅为 0、1 或 2

核心思想:
多源BFS：将所有腐烂的橘子加入队列，进行BFS，记录时间。最后检查是否还有新鲜橘子。
时间复杂度: O(m * n)
空间复杂度: O(m * n)
"""


class Solution:
    def orangesRotting(self, grid):
        """
        多源BFS
        """
        from collections import deque
        
        m, n = len(grid), len(grid[0])
        queue = deque()
        fresh_count = 0
        
        # 找到所有腐烂的橘子并统计新鲜橘子数量
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    queue.append((i, j, 0))
                elif grid[i][j] == 1:
                    fresh_count += 1
        
        if fresh_count == 0:
            return 0
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        max_time = 0
        
        while queue:
            i, j, time = queue.popleft()
            max_time = max(max_time, time)
            
            for di, dj in directions:
                ni, nj = i + di, j + dj
                if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1:
                    grid[ni][nj] = 2
                    fresh_count -= 1
                    queue.append((ni, nj, time + 1))
        
        return max_time if fresh_count == 0 else -1


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    grid1 = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
    print(f"输入: {grid1}")
    result1 = solution.orangesRotting([row[:] for row in grid1])
    print(f"输出: {result1}")  # 4
    
    # 测试用例 2
    grid2 = [[2, 1, 1], [0, 1, 1], [1, 0, 1]]
    print(f"\n输入: {grid2}")
    result2 = solution.orangesRotting([row[:] for row in grid2])
    print(f"输出: {result2}")  # -1
