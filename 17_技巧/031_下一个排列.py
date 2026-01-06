# -*- coding: utf-8 -*-
"""
LeetCode 031. 下一个排列

题目链接: https://leetcode.cn/problems/next-permutation/

难度: 中等
标签: 数组, 双指针

题目描述:
整数数组的一个 排列  就是将其所有成员以序列或线性顺序排列。

例如，arr = [1,2,3] ，以下这些都可以视作 arr 的排列：[1,2,3]、[1,3,2]、[3,1,2]、[2,3,1] 。
整数数组的 下一个排列 是指其整数的下一个字典序更大的排列。更正式地，如果数组的所有排列根据其字典顺序从小到大排列在一个容器中，那么数组的 下一个排列 就是在这个有序容器中排在它后面的那个排列。如果不存在下一个更大的排列，那么这个数组必须重排为字典序最小的排列（即，其元素按升序排列）。

例如，arr = [1,2,3] 的下一个排列是 [1,3,2] 。
类似地，arr = [2,3,1] 的下一个排列是 [3,1,2] 。
而 arr = [3,2,1] 的下一个排列是 [1,2,3] ，因为 [3,2,1] 不存在一个字典序更大的排列。

给你一个整数数组 nums ，找出 nums 的下一个排列。

必须 原地 修改，只允许使用额外常数空间。

示例 1:
输入: nums = [1,2,3]
输出: [1,3,2]

示例 2:
输入: nums = [3,2,1]
输出: [1,2,3]

示例 3:
输入: nums = [1,1,5]
输出: [1,5,1]

提示:
- 1 <= nums.length <= 100
- 0 <= nums[i] <= 100

核心思想:
1. 从右往左找第一个降序的位置i（nums[i] < nums[i+1]）
2. 从右往左找第一个大于nums[i]的位置j
3. 交换nums[i]和nums[j]
4. 反转i+1到末尾的部分
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def nextPermutation(self, nums):
        """
        找下一个排列
        """
        n = len(nums)
        i = n - 2
        
        # 从右往左找第一个降序的位置
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        
        if i >= 0:
            # 从右往左找第一个大于nums[i]的位置
            j = n - 1
            while j > i and nums[j] <= nums[i]:
                j -= 1
            # 交换
            nums[i], nums[j] = nums[j], nums[i]
        
        # 反转i+1到末尾
        left, right = i + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 2, 3]
    print(f"输入: {nums1}")
    solution.nextPermutation(nums1)
    print(f"输出: {nums1}")  # [1, 3, 2]
    
    # 测试用例 2
    nums2 = [3, 2, 1]
    print(f"\n输入: {nums2}")
    solution.nextPermutation(nums2)
    print(f"输出: {nums2}")  # [1, 2, 3]
    
    # 测试用例 3
    nums3 = [1, 1, 5]
    print(f"\n输入: {nums3}")
    solution.nextPermutation(nums3)
    print(f"输出: {nums3}")  # [1, 5, 1]
