# -*- coding: utf-8 -*-
"""
LeetCode 322. 零钱兑换

题目链接: https://leetcode.cn/problems/coin-change/

难度: 中等
标签: 广度优先搜索, 数组, 动态规划

题目描述:
给你一个整数数组 coins ，表示不同面额的硬币；以及一个整数 amount ，表示总金额。

计算并返回可以凑成总金额所需的 最少的硬币个数 。如果没有任何一种硬币组合能组成总金额，返回 -1 。

你可以认为每种硬币的数量是无限的。

示例 1:
输入: coins = [1, 2, 5], amount = 11
输出: 3
解释: 11 = 5 + 5 + 1

示例 2:
输入: coins = [2], amount = 3
输出: -1

示例 3:
输入: coins = [1], amount = 0
输出: 0

提示:
- 1 <= coins.length <= 12
- 1 <= coins[i] <= 2^31 - 1
- 0 <= amount <= 10^4

核心思想:
完全背包DP：dp[i] = min(dp[i], dp[i - coin] + 1)
对于每个金额i，尝试所有可能的硬币。
时间复杂度: O(amount * len(coins))
空间复杂度: O(amount)
"""


class Solution:
    def coinChange(self, coins, amount):
        """
        完全背包DP
        """
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        
        for coin in coins:
            for i in range(coin, amount + 1):
                dp[i] = min(dp[i], dp[i - coin] + 1)
        
        return dp[amount] if dp[amount] != float('inf') else -1


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    coins1 = [1, 2, 5]
    amount1 = 11
    print(f"输入: coins = {coins1}, amount = {amount1}")
    result1 = solution.coinChange(coins1, amount1)
    print(f"输出: {result1}")  # 3
    
    # 测试用例 2
    coins2 = [2]
    amount2 = 3
    print(f"\n输入: coins = {coins2}, amount = {amount2}")
    result2 = solution.coinChange(coins2, amount2)
    print(f"输出: {result2}")  # -1
