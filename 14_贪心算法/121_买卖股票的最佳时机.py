# -*- coding: utf-8 -*-
"""
LeetCode 121. 买卖股票的最佳时机

题目链接: https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/

难度: 简单
标签: 数组, 动态规划

题目描述:
给定一个数组 prices ，它的第 i 个元素 prices[i] 表示一支给定股票第 i 天的价格。

你只能选择 某一天 买入这只股票，并选择在 未来的某一个不同的日子 卖出该股票。设计一个算法来计算你所能获取的最大利润。

返回你可以从这笔交易中获取的最大利润。如果你不能获取任何利润，返回 0 。

示例 1:
输入: [7,1,5,3,6,4]
输出: 5
解释: 在第 2 天（股票价格 = 1）的时候买入，在第 5 天（股票价格 = 6）的时候卖出，最大利润 = 6-1 = 5 。
     注意利润不能是 7-1 = 6, 因为卖出价格需要大于买入价格；同时，你不能在买入前卖出股票。

示例 2:
输入: prices = [7,6,4,3,1]
输出: 0
解释: 在这种情况下, 交易无法完成, 所以最大利润为 0。

提示:
- 1 <= prices.length <= 10^5
- 0 <= prices[i] <= 10^4

核心思想:
贪心：遍历数组，记录最低价格，计算每天卖出能获得的最大利润。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def maxProfit(self, prices):
        """
        贪心算法
        """
        if not prices:
            return 0
        
        min_price = prices[0]
        max_profit = 0
        
        for price in prices:
            # 更新最低价格
            min_price = min(min_price, price)
            # 计算当前卖出能获得的最大利润
            max_profit = max(max_profit, price - min_price)
        
        return max_profit


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    prices1 = [7, 1, 5, 3, 6, 4]
    print(f"输入: {prices1}")
    result1 = solution.maxProfit(prices1)
    print(f"输出: {result1}")  # 5
    
    # 测试用例 2
    prices2 = [7, 6, 4, 3, 1]
    print(f"\n输入: {prices2}")
    result2 = solution.maxProfit(prices2)
    print(f"输出: {result2}")  # 0
