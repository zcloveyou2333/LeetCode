# -*- coding: utf-8 -*-
"""
LeetCode 070. 爬楼梯

题目链接: https://leetcode.cn/problems/climbing-stairs/

难度: 简单
标签: 记忆化搜索, 数学, 动态规划

题目描述:
假设你正在爬楼梯。需要 n 阶你才能到达楼顶。

每次你可以爬 1 或 2 个台阶。你有多少种不同的方法可以爬到楼顶呢？

示例 1:
输入: n = 2
输出: 2
解释: 有两种方法可以爬到楼顶。
1. 1 阶 + 1 阶
2. 2 阶

示例 2:
输入: n = 3
输出: 3
解释: 有三种方法可以爬到楼顶。
1. 1 阶 + 1 阶 + 1 阶
2. 1 阶 + 2 阶
3. 2 阶 + 1 阶

提示:
- 1 <= n <= 45

核心思想:
动态规划：dp[i] = dp[i-1] + dp[i-2]
到达第i阶的方法数 = 从第i-1阶爬1步 + 从第i-2阶爬2步
本质是斐波那契数列。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def climbStairs(self, n):
        """
        动态规划（空间优化）
        """
        if n <= 2:
            return n
        
        prev2 = 1  # dp[0]
        prev1 = 2  # dp[1]
        
        for i in range(3, n + 1):
            current = prev1 + prev2
            prev2 = prev1
            prev1 = current
        
        return prev1


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    n1 = 2
    print(f"输入: n = {n1}")
    result1 = solution.climbStairs(n1)
    print(f"输出: {result1}")  # 2
    
    # 测试用例 2
    n2 = 3
    print(f"\n输入: n = {n2}")
    result2 = solution.climbStairs(n2)
    print(f"输出: {result2}")  # 3
