# -*- coding: utf-8 -*-
"""
LeetCode 035. 搜索插入位置

题目链接: https://leetcode.cn/problems/search-insert-position/

难度: 简单
标签: 数组, 二分查找

题目描述:
给定一个排序数组和一个目标值，在数组中找到目标值，并返回其索引。如果目标值不存在于数组中，返回它将会被按顺序插入的位置。

请必须使用时间复杂度为 O(log n) 的算法。

示例 1:
输入: nums = [1,3,5,6], target = 5
输出: 2

示例 2:
输入: nums = [1,3,5,6], target = 2
输出: 1

示例 3:
输入: nums = [1,3,5,6], target = 7
输出: 4

提示:
- 1 <= nums.length <= 10^4
- -10^4 <= nums[i] <= 10^4
- nums 为 无重复元素 的 升序 排列数组
- -10^4 <= target <= 10^4

核心思想:
二分查找：找到第一个大于等于target的位置。
时间复杂度: O(log n)
空间复杂度: O(1)
"""


class Solution:
    def searchInsert(self, nums, target):
        """
        二分查找
        """
        left, right = 0, len(nums) - 1
        
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        # 如果没找到，left就是插入位置
        return left


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 3, 5, 6]
    target1 = 5
    print(f"输入: nums = {nums1}, target = {target1}")
    result1 = solution.searchInsert(nums1, target1)
    print(f"输出: {result1}")  # 2
    
    # 测试用例 2
    target2 = 2
    print(f"\n输入: nums = {nums1}, target = {target2}")
    result2 = solution.searchInsert(nums1, target2)
    print(f"输出: {result2}")  # 1
    
    # 测试用例 3
    target3 = 7
    print(f"\n输入: nums = {nums1}, target = {target3}")
    result3 = solution.searchInsert(nums1, target3)
    print(f"输出: {result3}")  # 4
