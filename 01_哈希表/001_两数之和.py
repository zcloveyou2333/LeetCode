# -*- coding: utf-8 -*-
"""
LeetCode 001. 两数之和

题目链接: https://leetcode.cn/problems/two-sum/

难度: 简单
标签: 数组, 哈希表

题目描述:
给定一个整数数组 nums 和一个整数目标值 target，请你在该数组中找出 和为目标值 target  的那 两个 整数，并返回它们的数组下标。

你可以假设每种输入只会对应一个答案。但是，数组中同一个元素在答案里不能重复出现。

你可以按任意顺序返回答案。

示例 1:
输入: nums = [2,7,11,15], target = 9
输出: [0,1]
解释: 因为 nums[0] + nums[1] == 9 ，返回 [0, 1] 。

示例 2:
输入: nums = [3,2,4], target = 6
输出: [1,2]

示例 3:
输入: nums = [3,3], target = 6
输出: [0,1]

提示:
- 2 <= nums.length <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
- 只会存在一个有效答案

核心思想:
使用哈希表存储已遍历的元素及其索引，对于当前元素 nums[i]，查找 target - nums[i] 是否在哈希表中。
时间复杂度: O(n)
空间复杂度: O(n)
"""


class Solution:
    def twoSum(self, nums, target):
        """
        哈希表解法
        """
        hashmap = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in hashmap:
                return [hashmap[complement], i]
            hashmap[num] = i
        return []


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [2, 7, 11, 15]
    target1 = 9
    print(f"输入: nums = {nums1}, target = {target1}")
    print(f"输出: {solution.twoSum(nums1, target1)}")  # [0, 1]
    
    # 测试用例 2
    nums2 = [3, 2, 4]
    target2 = 6
    print(f"输入: nums = {nums2}, target = {target2}")
    print(f"输出: {solution.twoSum(nums2, target2)}")  # [1, 2]
    
    # 测试用例 3
    nums3 = [3, 3]
    target3 = 6
    print(f"输入: nums = {nums3}, target = {target3}")
    print(f"输出: {solution.twoSum(nums3, target3)}")  # [0, 1]
