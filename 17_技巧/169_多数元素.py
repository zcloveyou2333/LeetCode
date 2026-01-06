# -*- coding: utf-8 -*-
"""
LeetCode 169. 多数元素

题目链接: https://leetcode.cn/problems/majority-element/

难度: 简单
标签: 数组, 哈希表, 分治, 计数, 排序

题目描述:
给定一个大小为 n 的数组 nums ，返回其中的多数元素。多数元素是指在数组中出现次数 大于 ⌊ n/2 ⌋ 的元素。

你可以假设数组是非空的，并且给定的数组总是存在多数元素。

示例 1:
输入: nums = [3,2,3]
输出: 3

示例 2:
输入: nums = [2,2,1,1,1,2,2]
输出: 2

提示:
- n == nums.length
- 1 <= n <= 5 * 10^4
- -10^9 <= nums[i] <= 10^9

核心思想:
摩尔投票法：维护一个候选者和计数，相同+1，不同-1，计数为0时更换候选者。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def majorityElement(self, nums):
        """
        摩尔投票法
        """
        candidate = None
        count = 0
        
        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if num == candidate else -1
        
        return candidate


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [3, 2, 3]
    print(f"输入: {nums1}")
    result1 = solution.majorityElement(nums1)
    print(f"输出: {result1}")  # 3
    
    # 测试用例 2
    nums2 = [2, 2, 1, 1, 1, 2, 2]
    print(f"\n输入: {nums2}")
    result2 = solution.majorityElement(nums2)
    print(f"输出: {result2}")  # 2
