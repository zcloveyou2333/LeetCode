# -*- coding: utf-8 -*-
"""
LeetCode 118. 杨辉三角

题目链接: https://leetcode.cn/problems/pascals-triangle/

难度: 简单
标签: 数组, 动态规划

题目描述:
给定一个非负整数 numRows，生成「杨辉三角」的前 numRows 行。

在「杨辉三角」中，每个数是它左上方和右上方的数的和。

示例 1:
输入: numRows = 5
输出: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]

示例 2:
输入: numRows = 1
输出: [[1]]

提示:
- 1 <= numRows <= 30

核心思想:
动态规划：dp[i][j] = dp[i-1][j-1] + dp[i-1][j]
每行的第一个和最后一个元素都是1。
时间复杂度: O(numRows^2)
空间复杂度: O(numRows^2)
"""


class Solution:
    def generate(self, numRows):
        """
        动态规划
        """
        result = []
        
        for i in range(numRows):
            row = [1] * (i + 1)
            for j in range(1, i):
                row[j] = result[i - 1][j - 1] + result[i - 1][j]
            result.append(row)
        
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    numRows1 = 5
    print(f"输入: numRows = {numRows1}")
    result1 = solution.generate(numRows1)
    print(f"输出: {result1}")
    
    # 测试用例 2
    numRows2 = 1
    print(f"\n输入: numRows = {numRows2}")
    result2 = solution.generate(numRows2)
    print(f"输出: {result2}")
