# -*- coding: utf-8 -*-
"""
LeetCode 041. 缺失的第一个正数

题目链接: https://leetcode.cn/problems/first-missing-positive/

难度: 困难
标签: 数组, 哈希表

题目描述:
给你一个未排序的整数数组 nums ，请你找出其中没有出现的最小的正整数。

请你实现时间复杂度为 O(n) 并且只使用常数级别额外空间的解决方案。

示例 1:
输入: nums = [1,2,0]
输出: 3

示例 2:
输入: nums = [3,4,-1,1]
输出: 2

示例 3:
输入: nums = [7,8,9,11,12]
输出: 1

提示:
- 1 <= nums.length <= 10^5
- -2^31 <= nums[i] <= 2^31 - 1

核心思想:
原地哈希：将数字i放到索引i-1的位置上（如果1<=i<=n）。
然后遍历数组，第一个位置不正确的就是缺失的正数。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def firstMissingPositive(self, nums):
        """
        原地哈希
        """
        n = len(nums)
        
        # 将数字i放到索引i-1的位置上
        for i in range(n):
            # 当nums[i]在[1, n]范围内，且不在正确位置上时，进行交换
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                # 交换nums[i]和nums[nums[i]-1]
                nums[nums[i] - 1], nums[i] = nums[i], nums[nums[i] - 1]
        
        # 找到第一个位置不正确的
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1
        
        return n + 1


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 2, 0]
    print(f"输入: {nums1}")
    result1 = solution.firstMissingPositive(nums1)
    print(f"输出: {result1}")  # 3
    
    # 测试用例 2
    nums2 = [3, 4, -1, 1]
    print(f"\n输入: {nums2}")
    result2 = solution.firstMissingPositive(nums2)
    print(f"输出: {result2}")  # 2
    
    # 测试用例 3
    nums3 = [7, 8, 9, 11, 12]
    print(f"\n输入: {nums3}")
    result3 = solution.firstMissingPositive(nums3)
    print(f"输出: {result3}")  # 1
