# -*- coding: utf-8 -*-
"""
LeetCode 042. 接雨水

题目链接: https://leetcode.cn/problems/trapping-rain-water/

难度: 困难
标签: 栈, 数组, 双指针, 动态规划, 单调栈

题目描述:
给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，计算按此排列的柱子，下雨之后能接多少雨水。

示例 1:
输入: height = [0,1,0,2,1,0,1,3,2,1,2,1]
输出: 6
解释: 上面是由数组 [0,1,0,2,1,0,1,3,2,1,2,1] 表示的高度图，在这种情况下，可以接 6 个单位的雨水（蓝色部分表示雨水）。

示例 2:
输入: height = [4,2,0,3,2,5]
输出: 9

提示:
- n == height.length
- 1 <= n <= 2 * 10^4
- 0 <= height[i] <= 10^5

核心思想:
方法1: 双指针 - 对于每个位置，能接的雨水 = min(左边最高, 右边最高) - 当前高度
方法2: 单调栈 - 维护递减栈，遇到更高的柱子时计算雨水
时间复杂度: O(n)
空间复杂度: O(1) 双指针 / O(n) 单调栈
"""


class Solution:
    def trap(self, height):
        """
        双指针解法
        """
        if not height:
            return 0
        
        left, right = 0, len(height) - 1
        left_max, right_max = 0, 0
        water = 0
        
        while left < right:
            if height[left] < height[right]:
                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    water += left_max - height[left]
                left += 1
            else:
                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    water += right_max - height[right]
                right -= 1
        
        return water
    
    def trap_stack(self, height):
        """
        单调栈解法
        """
        stack = []
        water = 0
        
        for i in range(len(height)):
            while stack and height[i] > height[stack[-1]]:
                bottom = stack.pop()
                if not stack:
                    break
                width = i - stack[-1] - 1
                h = min(height[i], height[stack[-1]]) - height[bottom]
                water += width * h
            stack.append(i)
        
        return water


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    height1 = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    print(f"输入: {height1}")
    result1 = solution.trap(height1)
    print(f"输出: {result1}")  # 6
    
    # 测试用例 2
    height2 = [4, 2, 0, 3, 2, 5]
    print(f"\n输入: {height2}")
    result2 = solution.trap(height2)
    print(f"输出: {result2}")  # 9
