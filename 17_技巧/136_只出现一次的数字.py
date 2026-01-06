# -*- coding: utf-8 -*-
"""
LeetCode 136. 只出现一次的数字

题目链接: https://leetcode.cn/problems/single-number/

难度: 简单
标签: 位运算, 数组

题目描述:
给你一个 非空 整数数组 nums ，除了某个元素只出现一次以外，其余每个元素均出现两次。找出那个只出现了一次的元素。

你必须设计并实现线性时间复杂度的算法来解决此问题，且该算法只使用常量额外空间。

示例 1:
输入: nums = [2,2,1]
输出: 1

示例 2:
输入: nums = [4,1,2,1,2]
输出: 4

示例 3:
输入: nums = [1]
输出: 1

提示:
- 1 <= nums.length <= 3 * 10^4
- -3 * 10^4 <= nums[i] <= 3 * 10^4
- 除了某个元素只出现一次以外，其余每个元素均出现两次

核心思想:
位运算：使用异或运算，相同数字异或为0，0与任何数异或为原数。
所有数字异或的结果就是只出现一次的数字。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def singleNumber(self, nums):
        """
        异或运算
        """
        result = 0
        for num in nums:
            result ^= num
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [2, 2, 1]
    print(f"输入: {nums1}")
    result1 = solution.singleNumber(nums1)
    print(f"输出: {result1}")  # 1
    
    # 测试用例 2
    nums2 = [4, 1, 2, 1, 2]
    print(f"\n输入: {nums2}")
    result2 = solution.singleNumber(nums2)
    print(f"输出: {result2}")  # 4
