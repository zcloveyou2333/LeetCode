# -*- coding: utf-8 -*-
"""
LeetCode 283. 移动零

题目链接: https://leetcode.cn/problems/move-zeroes/

难度: 简单
标签: 数组, 双指针

题目描述:
给定一个数组 nums，编写一个函数将所有 0 移动到数组的末尾，同时保持非零元素的相对顺序。

请注意 ，必须在不复制数组的情况下原地对数组进行操作。

示例 1:
输入: nums = [0,1,0,3,12]
输出: [1,3,12,0,0]

示例 2:
输入: nums = [0]
输出: [0]

提示:
- 1 <= nums.length <= 10^4
- -2^31 <= nums[i] <= 2^31 - 1

核心思想:
使用快慢指针，快指针遍历数组，慢指针指向下一个非零元素应该放置的位置。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def moveZeroes(self, nums):
        """
        快慢指针解法
        """
        slow = 0  # 慢指针：指向下一个非零元素应该放置的位置
        
        # 快指针遍历数组
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow += 1


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [0, 1, 0, 3, 12]
    print(f"输入: {nums1}")
    solution.moveZeroes(nums1)
    print(f"输出: {nums1}")  # [1, 3, 12, 0, 0]
    
    # 测试用例 2
    nums2 = [0]
    print(f"\n输入: {nums2}")
    solution.moveZeroes(nums2)
    print(f"输出: {nums2}")  # [0]
    
    # 测试用例 3
    nums3 = [1, 2, 3, 4, 5]
    print(f"\n输入: {nums3}")
    solution.moveZeroes(nums3)
    print(f"输出: {nums3}")  # [1, 2, 3, 4, 5]
