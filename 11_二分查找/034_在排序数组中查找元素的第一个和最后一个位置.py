# -*- coding: utf-8 -*-
"""
LeetCode 034. 在排序数组中查找元素的第一个和最后一个位置

题目链接: https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array/

难度: 中等
标签: 数组, 二分查找

题目描述:
给你一个按照非递减顺序排列的整数数组 nums，和一个目标值 target。请你找出给定目标值在数组中的开始位置和结束位置。

如果数组中不存在目标值 target，返回 [-1, -1]。

你必须设计并实现时间复杂度为 O(log n) 的算法解决此问题。

示例 1:
输入: nums = [5,7,7,8,8,10], target = 8
输出: [3,4]

示例 2:
输入: nums = [5,7,7,8,8,10], target = 6
输出: [-1,-1]

示例 3:
输入: nums = [], target = 0
输出: [-1,-1]

提示:
- 0 <= nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9
- nums 是一个非递减数组
- -10^9 <= target <= 10^9

核心思想:
两次二分查找：
1. 查找第一个大于等于target的位置（左边界）
2. 查找第一个大于target的位置（右边界）
时间复杂度: O(log n)
空间复杂度: O(1)
"""


class Solution:
    def searchRange(self, nums, target):
        """
        两次二分查找
        """
        def find_left(nums, target):
            """查找左边界：第一个大于等于target的位置"""
            left, right = 0, len(nums) - 1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return left
        
        def find_right(nums, target):
            """查找右边界：第一个大于target的位置"""
            left, right = 0, len(nums) - 1
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] <= target:
                    left = mid + 1
                else:
                    right = mid - 1
            return right
        
        if not nums:
            return [-1, -1]
        
        left_bound = find_left(nums, target)
        right_bound = find_right(nums, target)
        
        # 检查是否找到target
        if left_bound <= right_bound < len(nums) and nums[left_bound] == target:
            return [left_bound, right_bound]
        else:
            return [-1, -1]


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [5, 7, 7, 8, 8, 10]
    target1 = 8
    print(f"输入: nums = {nums1}, target = {target1}")
    result1 = solution.searchRange(nums1, target1)
    print(f"输出: {result1}")  # [3, 4]
    
    # 测试用例 2
    target2 = 6
    print(f"\n输入: nums = {nums1}, target = {target2}")
    result2 = solution.searchRange(nums1, target2)
    print(f"输出: {result2}")  # [-1, -1]
