# -*- coding: utf-8 -*-
"""
LeetCode 084. 柱状图中最大的矩形

题目链接: https://leetcode.cn/problems/largest-rectangle-in-histogram/

难度: 困难
标签: 栈, 数组, 单调栈

题目描述:
给定 n 个非负整数，用来表示柱状图中各个柱子的高度。每个柱子彼此相邻，且宽度为 1 。

求在该柱状图中，能够勾勒出来的矩形的最大面积。

示例 1:
输入: heights = [2,1,5,6,2,3]
输出: 10
解释: 最大的矩形为图中红色区域，面积为 10

示例 2:
输入: heights = [2,4]
输出: 4

提示:
- 1 <= heights.length <= 10^5
- 0 <= heights[i] <= 10^4

核心思想:
单调栈：对于每个高度，计算以它为矩形高度的最大面积。
使用单调递增栈，当遇到更小的柱子时，计算之前柱子的最大矩形面积。
时间复杂度: O(n)
空间复杂度: O(n)
"""


class Solution:
    def largestRectangleArea(self, heights):
        """
        单调栈
        """
        stack = []
        max_area = 0
        
        for i, h in enumerate(heights):
            # 当栈不为空且当前高度小于栈顶高度
            while stack and h < heights[stack[-1]]:
                height = heights[stack.pop()]
                # 计算宽度
                width = i if not stack else i - stack[-1] - 1
                max_area = max(max_area, height * width)
            stack.append(i)
        
        # 处理栈中剩余的元素
        while stack:
            height = heights[stack.pop()]
            width = len(heights) if not stack else len(heights) - stack[-1] - 1
            max_area = max(max_area, height * width)
        
        return max_area


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    heights1 = [2, 1, 5, 6, 2, 3]
    print(f"输入: {heights1}")
    result1 = solution.largestRectangleArea(heights1)
    print(f"输出: {result1}")  # 10
    
    # 测试用例 2
    heights2 = [2, 4]
    print(f"\n输入: {heights2}")
    result2 = solution.largestRectangleArea(heights2)
    print(f"输出: {result2}")  # 4
