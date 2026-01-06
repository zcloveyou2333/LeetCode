# -*- coding: utf-8 -*-
"""
LeetCode 078. 子集

题目链接: https://leetcode.cn/problems/subsets/

难度: 中等
标签: 位运算, 数组, 回溯

题目描述:
给你一个整数数组 nums ，数组中的元素 互不相同 。返回该数组所有可能的子集（幂集）。

解集 不能 包含重复的子集。你可以按 任意顺序 返回解集。

示例 1:
输入: nums = [1,2,3]
输出: [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

示例 2:
输入: nums = [0]
输出: [[],[0]]

提示:
- 1 <= nums.length <= 10
- -10 <= nums[i] <= 10
- nums 中的所有元素 互不相同

核心思想:
回溯：每个元素可以选择或不选择。
方法1: 回溯 - 每个位置选或不选
方法2: 迭代 - 对于每个新元素，在已有子集基础上添加该元素
时间复杂度: O(2^n)
空间复杂度: O(2^n)
"""


class Solution:
    def subsets(self, nums):
        """
        回溯方法
        """
        result = []
        
        def backtrack(start, path):
            # 每个路径都是子集
            result.append(path[:])
            
            for i in range(start, len(nums)):
                # 选择
                path.append(nums[i])
                # 递归
                backtrack(i + 1, path)
                # 撤销
                path.pop()
        
        backtrack(0, [])
        return result
    
    def subsetsIterative(self, nums):
        """
        迭代方法
        """
        result = [[]]
        
        for num in nums:
            # 在已有子集基础上添加新元素
            new_subsets = []
            for subset in result:
                new_subsets.append(subset + [num])
            result.extend(new_subsets)
        
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 2, 3]
    print(f"输入: {nums1}")
    result1 = solution.subsets(nums1)
    print(f"输出: {result1}")
    
    # 测试用例 2
    nums2 = [0]
    print(f"\n输入: {nums2}")
    result2 = solution.subsets(nums2)
    print(f"输出: {result2}")
