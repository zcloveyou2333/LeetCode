# -*- coding: utf-8 -*-
"""
LeetCode 075. 颜色分类

题目链接: https://leetcode.cn/problems/sort-colors/

难度: 中等
标签: 数组, 双指针, 排序

题目描述:
给定一个包含红色、白色和蓝色、共 n 个元素的数组 nums ，原地对它们进行排序，使得相同颜色的元素相邻，并按照红色、白色、蓝色顺序排列。

我们使用整数 0、 1 和 2 分别表示红色、白色和蓝色。

必须在不使用库内置的 sort 函数的情况下解决这个问题。

示例 1:
输入: nums = [2,0,2,1,1,0]
输出: [0,0,1,1,2,2]

示例 2:
输入: nums = [2,0,1]
输出: [0,1,2]

提示:
- n == nums.length
- 1 <= n <= 300
- nums[i] 为 0、1 或 2

核心思想:
荷兰国旗问题：使用三指针，left指向0的右边界，right指向2的左边界，curr遍历。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def sortColors(self, nums):
        """
        三指针（荷兰国旗问题）
        """
        left = 0  # 0的右边界
        right = len(nums) - 1  # 2的左边界
        curr = 0
        
        while curr <= right:
            if nums[curr] == 0:
                nums[left], nums[curr] = nums[curr], nums[left]
                left += 1
                curr += 1
            elif nums[curr] == 2:
                nums[right], nums[curr] = nums[curr], nums[right]
                right -= 1
                # curr不增加，因为交换过来的元素还需要检查
            else:
                curr += 1


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [2, 0, 2, 1, 1, 0]
    print(f"输入: {nums1}")
    solution.sortColors(nums1)
    print(f"输出: {nums1}")  # [0, 0, 1, 1, 2, 2]
    
    # 测试用例 2
    nums2 = [2, 0, 1]
    print(f"\n输入: {nums2}")
    solution.sortColors(nums2)
    print(f"输出: {nums2}")  # [0, 1, 2]
