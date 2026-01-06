# -*- coding: utf-8 -*-
"""
LeetCode 416. 分割等和子集

题目链接: https://leetcode.cn/problems/partition-equal-subset-sum/

难度: 中等
标签: 数组, 动态规划

题目描述:
给你一个 只包含正整数 的 非空 数组 nums 。请你判断是否可以将这个数组分割成两个子集，使得两个子集的元素和相等。

示例 1:
输入: nums = [1,5,11,5]
输出: true
解释: 数组可以分割成 [1, 5, 5] 和 [11] 。

示例 2:
输入: nums = [1,2,3,5]
输出: false
解释: 数组不能分割成两个元素和相等的子集。

提示:
- 1 <= nums.length <= 200
- 1 <= nums[i] <= 100

核心思想:
0-1背包问题：转换为能否从数组中选出一些数，使得它们的和等于总和的一半。
dp[i][j] 表示前i个数能否组成和为j。
可以优化为一维数组：dp[j] = dp[j] or dp[j - nums[i]]
时间复杂度: O(n * sum)
空间复杂度: O(sum)
"""


class Solution:
    def canPartition(self, nums):
        """
        0-1背包DP
        """
        total = sum(nums)
        if total % 2 != 0:
            return False
        
        target = total // 2
        dp = [False] * (target + 1)
        dp[0] = True
        
        for num in nums:
            # 从后往前遍历，避免重复使用
            for j in range(target, num - 1, -1):
                dp[j] = dp[j] or dp[j - num]
        
        return dp[target]


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 5, 11, 5]
    print(f"输入: {nums1}")
    result1 = solution.canPartition(nums1)
    print(f"输出: {result1}")  # True
    
    # 测试用例 2
    nums2 = [1, 2, 3, 5]
    print(f"\n输入: {nums2}")
    result2 = solution.canPartition(nums2)
    print(f"输出: {result2}")  # False
