# -*- coding: utf-8 -*-
"""
LeetCode 153. 寻找旋转排序数组中的最小值

题目链接: https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array/

难度: 中等
标签: 数组, 二分查找

题目描述:
已知一个长度为 n 的数组，预先按照升序排列，经由 1 到 n 次 旋转 后，得到输入数组。例如，原数组 nums = [0,1,2,4,5,6,7] 在变化后可能得到：
- 若旋转 4 次，则可以得到 [4,5,6,7,0,1,2]
- 若旋转 7 次，则可以得到 [0,1,2,4,5,6,7]

注意，数组 [a[0], a[1], a[2], ..., a[n-1]] 旋转一次 的结果为数组 [a[n-1], a[0], a[1], a[2], ..., a[n-2]] 。

给你一个元素值 互不相同 的数组 nums ，它原来是一个升序排列的数组，并按上述情形进行了多次旋转。请你找出并返回数组中的 最小元素 。

你必须设计一个时间复杂度为 O(log n) 的算法解决此问题。

示例 1:
输入: nums = [3,4,5,1,2]
输出: 1
解释: 原数组为 [1,2,3,4,5] ，旋转 3 次得到输入数组。

示例 2:
输入: nums = [4,5,6,7,0,1,2]
输出: 0
解释: 原数组为 [0,1,2,4,5,6,7] ，旋转 4 次得到输入数组。

示例 3:
输入: nums = [11,13,15,17]
输出: 11
解释: 原数组为 [11,13,15,17] ，旋转 4 次得到输入数组。

提示:
- n == nums.length
- 1 <= n <= 5000
- -5000 <= nums[i] <= 5000
- nums 中的所有整数 互不相同
- nums 原来是一个升序排序的数组，并进行了 1 至 n 次旋转

核心思想:
二分查找：最小值在旋转点，比较mid和right判断最小值在哪一半。
时间复杂度: O(log n)
空间复杂度: O(1)
"""


class Solution:
    def findMin(self, nums):
        """
        二分查找
        """
        left, right = 0, len(nums) - 1
        
        while left < right:
            mid = (left + right) // 2
            
            # 比较mid和right
            if nums[mid] > nums[right]:
                # 最小值在右半段
                left = mid + 1
            else:
                # 最小值在左半段（包括mid）
                right = mid
        
        return nums[left]


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [3, 4, 5, 1, 2]
    print(f"输入: {nums1}")
    result1 = solution.findMin(nums1)
    print(f"输出: {result1}")  # 1
    
    # 测试用例 2
    nums2 = [4, 5, 6, 7, 0, 1, 2]
    print(f"\n输入: {nums2}")
    result2 = solution.findMin(nums2)
    print(f"输出: {result2}")  # 0
    
    # 测试用例 3
    nums3 = [11, 13, 15, 17]
    print(f"\n输入: {nums3}")
    result3 = solution.findMin(nums3)
    print(f"输出: {result3}")  # 11
