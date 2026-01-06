# -*- coding: utf-8 -*-
"""
LeetCode 011. 盛最多水的容器

题目链接: https://leetcode.cn/problems/container-with-most-water/

难度: 中等
标签: 贪心, 数组, 双指针

题目描述:
给定一个长度为 n 的整数数组 height 。有 n 条垂线，第 i 条线的两个端点是 (i, 0) 和 (i, height[i]) 。

找出其中的两条线，使得它们与 x 轴共同构成的容器可以容纳最多的水。

返回容器可以储存的最大水量。

说明：你不能倾斜容器。

示例 1:
输入: height = [1,8,6,2,5,4,8,3,7]
输出: 49
解释: 图中垂直线代表输入数组 [1,8,6,2,5,4,8,3,7]。在此情况下，容器能够容纳水（表示为蓝色部分）的最大值为 49。

示例 2:
输入: height = [1,1]
输出: 1

提示:
- n == height.length
- 2 <= n <= 10^5
- 0 <= height[i] <= 10^4

核心思想:
使用双指针，从两端向中间移动。每次移动高度较小的指针，因为移动高度较大的指针不会增加面积。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def maxArea(self, height):
        """
        双指针解法
        """
        left, right = 0, len(height) - 1
        max_area = 0
        
        while left < right:
            # 计算当前面积
            width = right - left
            current_area = width * min(height[left], height[right])
            max_area = max(max_area, current_area)
            
            # 移动高度较小的指针
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        
        return max_area


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    height1 = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    print(f"输入: {height1}")
    result1 = solution.maxArea(height1)
    print(f"输出: {result1}")  # 49
    
    # 测试用例 2
    height2 = [1, 1]
    print(f"\n输入: {height2}")
    result2 = solution.maxArea(height2)
    print(f"输出: {result2}")  # 1
