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
        # # 创建一个空哈希表，用来存储：{数字值: 该数字的索引}
        # # 例如：{2: 0, 7: 1} 表示数字2在索引0，数字7在索引1
        # hashmap = {}
        
        # # 遍历数组，enumerate 同时获取索引 i 和对应的数字 num
        # # 例如：nums = [2,7,11,15]，第一次循环 i=0, num=2；第二次 i=1, num=7
        # for i, num in enumerate(nums):
        #     # 计算"补数"：如果当前数字是 num，那么需要的另一个数字就是 target - num
        #     # 例如：target=9, num=2，那么 complement = 9-2 = 7（需要找数字7）
        #     complement = target - num
            
        #     # 检查这个"补数"是否已经在哈希表中（即之前是否见过这个数字）
        #     # 如果找到了，说明找到了两个数：之前见过的 complement 和当前的 num
        #     if complement in hashmap:
        #         # 返回两个索引：[补数的索引, 当前数字的索引]
        #         # hashmap[complement] 是之前存储的补数的索引
        #         # i 是当前数字的索引
        #         return [hashmap[complement], i]
            
        #     # 如果没找到补数，就把当前数字和它的索引存入哈希表
        #     # 这样后面遍历时，如果遇到 complement，就能快速找到当前这个数字
        #     # 注意：先查表再存表，避免自己和自己匹配（例如 num=3, target=6, complement=3）
        #     hashmap[num] = i
        
        # # 如果遍历完整个数组都没找到，返回空列表（题目保证有答案，这行通常不会执行）
        # return []
        mp = {}
        for i, num in enumerate(nums):
            num_2 = target - num
            if num_2 in mp:
                return [mp[num_2], i]
            mp[num] = i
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
