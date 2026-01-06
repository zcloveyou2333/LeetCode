# -*- coding: utf-8 -*-
"""
LeetCode 046. 全排列

题目链接: https://leetcode.cn/problems/permutations/

难度: 中等
标签: 数组, 回溯

题目描述:
给定一个不含重复数字的数组 nums ，返回其 所有可能的全排列 。你可以 按任意顺序 返回答案。

示例 1:
输入: nums = [1,2,3]
输出: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]

示例 2:
输入: nums = [0,1]
输出: [[0,1],[1,0]]

示例 3:
输入: nums = [1]
输出: [[1]]

提示:
- 1 <= nums.length <= 6
- -10 <= nums[i] <= 10
- nums 中的所有整数 互不相同

核心思想:
回溯算法模板：
1. 选择：选择一个未使用的数字
2. 递归：继续选择下一个数字
3. 撤销：回溯，恢复状态
时间复杂度: O(n! * n)
空间复杂度: O(n)
"""


class Solution:
    def permute(self, nums):
        """
        回溯算法
        """
        result = []
        used = [False] * len(nums)
        
        def backtrack(path):
            # 终止条件：路径长度等于数组长度
            if len(path) == len(nums):
                result.append(path[:])
                return
            
            for i in range(len(nums)):
                if not used[i]:
                    # 做选择
                    path.append(nums[i])
                    used[i] = True
                    
                    # 递归
                    backtrack(path)
                    
                    # 撤销选择
                    path.pop()
                    used[i] = False
        
        backtrack([])
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 2, 3]
    print(f"输入: {nums1}")
    result1 = solution.permute(nums1)
    print(f"输出: {result1}")
    
    # 测试用例 2
    nums2 = [0, 1]
    print(f"\n输入: {nums2}")
    result2 = solution.permute(nums2)
    print(f"输出: {result2}")
