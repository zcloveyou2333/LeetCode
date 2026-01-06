# -*- coding: utf-8 -*-
"""
LeetCode 287. 寻找重复数

题目链接: https://leetcode.cn/problems/find-the-duplicate-number/

难度: 中等
标签: 位运算, 数组, 双指针, 二分查找

题目描述:
给定一个包含 n + 1 个整数的数组 nums ，其数字都在 [1, n] 范围内（包括 1 和 n），可知至少存在一个重复的整数。

假设 nums 只有 一个重复的整数 ，返回 这个重复的数 。

你设计的解决方案必须 不修改 数组 nums 且只用常量级 O(1) 的额外空间。

示例 1:
输入: nums = [1,3,4,2,2]
输出: 2

示例 2:
输入: nums = [3,1,3,4,2]
输出: 3

提示:
- 1 <= n <= 10^5
- nums.length == n + 1
- 1 <= nums[i] <= n
- nums 中 只有一个整数 出现 两次或多次 ，其余整数均只出现 一次

核心思想:
将数组看作链表，使用快慢指针找环（类似环形链表II）。
因为数组有重复数字，所以必然存在环，环的入口就是重复的数字。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def findDuplicate(self, nums):
        """
        快慢指针（Floyd判圈算法）
        """
        # 快慢指针找相遇点
        slow = fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        
        # 找环入口
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        
        return slow


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 3, 4, 2, 2]
    print(f"输入: {nums1}")
    result1 = solution.findDuplicate(nums1)
    print(f"输出: {result1}")  # 2
    
    # 测试用例 2
    nums2 = [3, 1, 3, 4, 2]
    print(f"\n输入: {nums2}")
    result2 = solution.findDuplicate(nums2)
    print(f"输出: {result2}")  # 3
