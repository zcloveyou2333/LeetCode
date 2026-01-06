# -*- coding: utf-8 -*-
"""
LeetCode 300. 最长递增子序列

题目链接: https://leetcode.cn/problems/longest-increasing-subsequence/

难度: 中等
标签: 数组, 二分查找, 动态规划

题目描述:
给你一个整数数组 nums ，找到其中最长严格递增子序列的长度。

子序列 是由数组派生而来的序列，删除（或不删除）数组中的元素而不改变其余元素的顺序。例如，[3,6,2,7] 是数组 [0,3,1,6,2,2,7] 的子序列。

示例 1:
输入: nums = [10,9,2,5,3,7,101,18]
输出: 4
解释: 最长递增子序列是 [2,3,7,18]，因此长度为 4 。

示例 2:
输入: nums = [0,1,0,3,2,3]
输出: 4

示例 3:
输入: nums = [7,7,7,7,7,7,7]
输出: 1

提示:
- 1 <= nums.length <= 2500
- -10^4 <= nums[i] <= 10^4

核心思想:
方法1: 动态规划 - dp[i] = max(dp[j]) + 1，其中 j < i 且 nums[j] < nums[i]
方法2: 二分查找 + 贪心 - 维护一个递增序列，使用二分查找插入位置
时间复杂度: O(n^2) DP / O(n log n) 二分查找
空间复杂度: O(n)
"""


class Solution:
    def lengthOfLIS(self, nums):
        """
        动态规划
        """
        n = len(nums)
        dp = [1] * n
        
        for i in range(1, n):
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        
        return max(dp)
    
    def lengthOfLISBinary(self, nums):
        """
        二分查找 + 贪心
        """
        tails = []  # tails[i] 表示长度为 i+1 的递增子序列的最小末尾元素
        
        for num in nums:
            left, right = 0, len(tails)
            while left < right:
                mid = (left + right) // 2
                if tails[mid] < num:
                    left = mid + 1
                else:
                    right = mid
            
            if left == len(tails):
                tails.append(num)
            else:
                tails[left] = num
        
        return len(tails)


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [10, 9, 2, 5, 3, 7, 101, 18]
    print(f"输入: {nums1}")
    result1 = solution.lengthOfLIS(nums1)
    print(f"输出: {result1}")  # 4
    
    # 测试用例 2
    nums2 = [0, 1, 0, 3, 2, 3]
    print(f"\n输入: {nums2}")
    result2 = solution.lengthOfLIS(nums2)
    print(f"输出: {result2}")  # 4
