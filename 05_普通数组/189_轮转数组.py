# -*- coding: utf-8 -*-
"""
LeetCode 189. 轮转数组

题目链接: https://leetcode.cn/problems/rotate-array/

难度: 中等
标签: 数组, 数学, 双指针

题目描述:
给定一个整数数组 nums，将数组中的元素向右轮转 k 个位置，其中 k 是非负数。

示例 1:
输入: nums = [1,2,3,4,5,6,7], k = 3
输出: [5,6,7,1,2,3,4]
解释:
向右轮转 1 步: [7,1,2,3,4,5,6]
向右轮转 2 步: [6,7,1,2,3,4,5]
向右轮转 3 步: [5,6,7,1,2,3,4]

示例 2:
输入: nums = [-1,-100,3,99], k = 2
输出: [3,99,-1,-100]
解释:
向右轮转 1 步: [99,-1,-100,3]
向右轮转 2 步: [3,99,-1,-100]

提示:
- 1 <= nums.length <= 10^5
- -2^31 <= nums[i] <= 2^31 - 1
- 0 <= k <= 10^5

核心思想:
方法1: 三次反转 - reverse(0, n-k-1) → reverse(n-k, n-1) → reverse(0, n-1)
方法2: 使用额外数组
时间复杂度: O(n)
空间复杂度: O(1) 三次反转 / O(n) 额外数组
"""


class Solution:
    def rotate(self, nums, k):
        """
        三次反转法
        """
        n = len(nums)
        k = k % n  # 处理k大于n的情况
        
        def reverse(start, end):
            while start < end:
                nums[start], nums[end] = nums[end], nums[start]
                start += 1
                end -= 1
        
        # 反转整个数组
        reverse(0, n - 1)
        # 反转前k个元素
        reverse(0, k - 1)
        # 反转后n-k个元素
        reverse(k, n - 1)


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 2, 3, 4, 5, 6, 7]
    k1 = 3
    print(f"输入: nums = {nums1}, k = {k1}")
    solution.rotate(nums1, k1)
    print(f"输出: {nums1}")  # [5, 6, 7, 1, 2, 3, 4]
    
    # 测试用例 2
    nums2 = [-1, -100, 3, 99]
    k2 = 2
    print(f"\n输入: nums = {nums2}, k = {k2}")
    solution.rotate(nums2, k2)
    print(f"输出: {nums2}")  # [3, 99, -1, -100]
