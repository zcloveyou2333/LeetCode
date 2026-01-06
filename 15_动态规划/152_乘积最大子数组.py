# -*- coding: utf-8 -*-
"""
LeetCode 152. 乘积最大子数组

题目链接: https://leetcode.cn/problems/maximum-product-subarray/

难度: 中等
标签: 数组, 动态规划

题目描述:
给你一个整数数组 nums ，请你找出数组中乘积最大的非空连续子数组（该子数组中至少包含一个数字），并返回该子数组所对应的乘积。

测试用例的答案是一个 32-位 整数。

子数组 是数组的连续子序列。

示例 1:
输入: nums = [2,3,-2,4]
输出: 6
解释: 子数组 [2,3] 有最大乘积 6。

示例 2:
输入: nums = [-2,0,-1]
输出: 0
解释: 结果不能为 2, 因为 [-2,-1] 不是子数组。

提示:
- 1 <= nums.length <= 2 * 10^4
- -10 <= nums[i] <= 10
- nums 的任何前缀或后缀的乘积都 保证 是一个 32-位 整数

核心思想:
动态规划：由于负数×负数=正数，需要同时维护最大值和最小值。
max_dp[i] = max(nums[i], max_dp[i-1] * nums[i], min_dp[i-1] * nums[i])
min_dp[i] = min(nums[i], max_dp[i-1] * nums[i], min_dp[i-1] * nums[i])
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def maxProduct(self, nums):
        """
        动态规划（同时维护最大值和最小值）
        """
        if not nums:
            return 0
        
        max_prod = min_prod = result = nums[0]
        
        for i in range(1, len(nums)):
            # 如果当前数是负数，交换最大值和最小值
            if nums[i] < 0:
                max_prod, min_prod = min_prod, max_prod
            
            # 更新最大值和最小值
            max_prod = max(nums[i], max_prod * nums[i])
            min_prod = min(nums[i], min_prod * nums[i])
            
            # 更新结果
            result = max(result, max_prod)
        
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [2, 3, -2, 4]
    print(f"输入: {nums1}")
    result1 = solution.maxProduct(nums1)
    print(f"输出: {result1}")  # 6
    
    # 测试用例 2
    nums2 = [-2, 0, -1]
    print(f"\n输入: {nums2}")
    result2 = solution.maxProduct(nums2)
    print(f"输出: {result2}")  # 0
