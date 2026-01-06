# -*- coding: utf-8 -*-
"""
LeetCode 739. 每日温度

题目链接: https://leetcode.cn/problems/daily-temperatures/

难度: 中等
标签: 栈, 数组, 单调栈

题目描述:
给定一个整数数组 temperatures ，表示每天的温度，返回一个数组 answer ，其中 answer[i] 是指对于第 i 天，下一个更高温度出现在几天后。如果气温在这之后都不会升高，请在该位置用 0 来代替。

示例 1:
输入: temperatures = [73,74,75,71,69,72,76,73]
输出: [1,1,4,2,1,1,0,0]

示例 2:
输入: temperatures = [30,40,50,60]
输出: [1,1,1,0]

示例 3:
输入: temperatures = [30,60,90]
输出: [1,1,0]

提示:
- 1 <= temperatures.length <= 10^5
- 30 <= temperatures[i] <= 100

核心思想:
单调栈：维护一个递减栈，栈中存储索引。当遇到更高的温度时，计算天数差。
时间复杂度: O(n)
空间复杂度: O(n)
"""


class Solution:
    def dailyTemperatures(self, temperatures):
        """
        单调栈
        """
        n = len(temperatures)
        result = [0] * n
        stack = []  # 存储索引
        
        for i in range(n):
            # 当栈不为空且当前温度大于栈顶温度
            while stack and temperatures[i] > temperatures[stack[-1]]:
                prev_index = stack.pop()
                result[prev_index] = i - prev_index
            stack.append(i)
        
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    temperatures1 = [73, 74, 75, 71, 69, 72, 76, 73]
    print(f"输入: {temperatures1}")
    result1 = solution.dailyTemperatures(temperatures1)
    print(f"输出: {result1}")  # [1, 1, 4, 2, 1, 1, 0, 0]
    
    # 测试用例 2
    temperatures2 = [30, 40, 50, 60]
    print(f"\n输入: {temperatures2}")
    result2 = solution.dailyTemperatures(temperatures2)
    print(f"输出: {result2}")  # [1, 1, 1, 0]
