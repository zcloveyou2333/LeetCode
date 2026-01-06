# -*- coding: utf-8 -*-
"""
LeetCode 053. 最大子数组和

题目链接: https://leetcode.cn/problems/maximum-subarray/

难度: 中等
标签: 数组, 分治, 动态规划

题目描述:
给你一个整数数组 nums ，请你找出一个具有最大和的连续子数组（子数组最少包含一个元素），返回其最大和。

子数组 是数组中的一个连续部分。

示例 1:
输入: nums = [-2,1,-3,4,-1,2,1,-5,4]
输出: 6
解释: 连续子数组 [4,-1,2,1] 的和最大，为 6 。

示例 2:
输入: nums = [1]
输出: 1

示例 3:
输入: nums = [5,4,-1,7,8]
输出: 23

提示:
- 1 <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4

核心思想:
动态规划/贪心：dp[i] = max(nums[i], dp[i-1] + nums[i])
或者：如果当前和小于0，则重新开始计算。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def maxSubArray(self, nums):
        """
        动态规划（空间优化）
        """
        max_sum = nums[0]
        current_sum = nums[0]
        
        for i in range(1, len(nums)):
            # 如果当前和小于0，重新开始
            current_sum = max(nums[i], current_sum + nums[i])
            max_sum = max(max_sum, current_sum)
        
        return max_sum


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    print(f"输入: {nums1}")
    result1 = solution.maxSubArray(nums1)
    print(f"输出: {result1}")  # 6
    
    # 测试用例 2
    nums2 = [1]
    print(f"\n输入: {nums2}")
    result2 = solution.maxSubArray(nums2)
    print(f"输出: {result2}")  # 1
    
    # 测试用例 3
    nums3 = [5, 4, -1, 7, 8]
    print(f"\n输入: {nums3}")
    result3 = solution.maxSubArray(nums3)
    print(f"输出: {result3}")  # 23
