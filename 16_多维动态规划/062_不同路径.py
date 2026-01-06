# -*- coding: utf-8 -*-
"""
LeetCode 062. 不同路径

题目链接: https://leetcode.cn/problems/unique-paths/

难度: 中等
标签: 数学, 动态规划, 组合数学

题目描述:
一个机器人位于一个 m x n 网格的左上角 （起始点在下图中标记为 "Start" ）。

机器人每次只能向下或者向右移动一步。机器人试图达到网格的右下角（在下图中标记为 "Finish" ）。

问总共有多少条不同的路径？

示例 1:
输入: m = 3, n = 7
输出: 28

示例 2:
输入: m = 3, n = 2
输出: 3
解释:
从左上角开始，总共有 3 条路径可以到达右下角。
1. 向右 -> 向下 -> 向下
2. 向下 -> 向下 -> 向右
3. 向下 -> 向右 -> 向下

示例 3:
输入: m = 7, n = 3
输出: 28

示例 4:
输入: m = 3, n = 3
输出: 6

提示:
- 1 <= m, n <= 100
- 题目数据保证答案小于等于 2 * 10^9

核心思想:
动态规划：dp[i][j] = dp[i-1][j] + dp[i][j-1]
只能从上方或左方到达当前位置。
时间复杂度: O(m * n)
空间复杂度: O(m * n) 可以优化到O(n)
"""


class Solution:
    def uniquePaths(self, m, n):
        """
        动态规划
        """
        # dp[i][j] 表示到达(i,j)的路径数
        dp = [[1] * n for _ in range(m)]
        
        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
        
        return dp[m - 1][n - 1]
    
    def uniquePathsOptimized(self, m, n):
        """
        空间优化：只使用一维数组
        """
        dp = [1] * n
        
        for i in range(1, m):
            for j in range(1, n):
                dp[j] += dp[j - 1]
        
        return dp[n - 1]


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    m1, n1 = 3, 7
    print(f"输入: m = {m1}, n = {n1}")
    result1 = solution.uniquePaths(m1, n1)
    print(f"输出: {result1}")  # 28
    
    # 测试用例 2
    m2, n2 = 3, 2
    print(f"\n输入: m = {m2}, n = {n2}")
    result2 = solution.uniquePaths(m2, n2)
    print(f"输出: {result2}")  # 3
