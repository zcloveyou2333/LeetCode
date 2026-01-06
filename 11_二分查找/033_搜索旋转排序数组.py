# -*- coding: utf-8 -*-
"""
LeetCode 033. 搜索旋转排序数组

题目链接: https://leetcode.cn/problems/search-in-rotated-sorted-array/

难度: 中等
标签: 数组, 二分查找

题目描述:
整数数组 nums 按升序排列，数组中的值 互不相同 。

在传递给函数之前，nums 在预先未知的某个下标 k（0 <= k < nums.length）上进行了 旋转，使数组变为 [nums[k], nums[k+1], ..., nums[n-1], nums[0], nums[1], ..., nums[k-1]]（下标 从 0 开始 计数）。例如， [0,1,2,4,5,6,7] 在下标 3 处经旋转后可能变为 [4,5,6,7,0,1,2] 。

给你 旋转后 的数组 nums 和一个整数 target ，如果 nums 中存在这个目标值 target ，则返回它的下标，否则返回 -1 。

你必须设计一个时间复杂度为 O(log n) 的算法解决此问题。

示例 1:
输入: nums = [4,5,6,7,0,1,2], target = 0
输出: 4

示例 2:
输入: nums = [4,5,6,7,0,1,2], target = 3
输出: -1

示例 3:
输入: nums = [1], target = 0
输出: -1

提示:
- 1 <= nums.length <= 5000
- -10^4 <= nums[i] <= 10^4
- nums 中的每个值都 独一无二
- nums 肯定会在某个点上旋转
- -10^4 <= target <= 10^4

核心思想:
二分查找：判断mid在左半段还是右半段，然后判断target在哪一半。
时间复杂度: O(log n)
空间复杂度: O(1)
"""


class Solution:
    def search(self, nums, target):
        """
        二分查找
        """
        left, right = 0, len(nums) - 1
        
        while left <= right:
            mid = (left + right) // 2
            
            if nums[mid] == target:
                return mid
            
            # 判断mid在左半段还是右半段
            if nums[mid] >= nums[left]:
                # mid在左半段（升序部分）
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                # mid在右半段（升序部分）
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        
        return -1


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [4, 5, 6, 7, 0, 1, 2]
    target1 = 0
    print(f"输入: nums = {nums1}, target = {target1}")
    result1 = solution.search(nums1, target1)
    print(f"输出: {result1}")  # 4
    
    # 测试用例 2
    target2 = 3
    print(f"\n输入: nums = {nums1}, target = {target2}")
    result2 = solution.search(nums1, target2)
    print(f"输出: {result2}")  # -1
