# -*- coding: utf-8 -*-
"""
LeetCode 015. 三数之和

题目链接: https://leetcode.cn/problems/3sum/

难度: 中等
标签: 数组, 双指针, 排序

题目描述:
给你一个整数数组 nums ，判断是否存在三元组 [nums[i], nums[j], nums[k]] 满足 i != j、i != k 且 j != k ，
同时还满足 nums[i] + nums[j] + nums[k] == 0 。请你返回所有和为 0 且不重复的三元组。

注意：答案中不可以包含重复的三元组。

示例 1:
输入: nums = [-1,0,1,2,-1,-4]
输出: [[-1,-1,2],[-1,0,1]]
解释:
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0 。
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0 。
不同的三元组是 [-1,0,1] 和 [-1,-1,2] 。
注意，输出的顺序和三元组的顺序并不重要。

示例 2:
输入: nums = [0,1,1]
输出: []
解释: 唯一可能的三元组和不为 0 。

示例 3:
输入: nums = [0,0,0]
输出: [[0,0,0]]
解释: 唯一可能的三元组和为 0 。

提示:
- 3 <= nums.length <= 3000
- -10^5 <= nums[i] <= 10^5

核心思想:
1. 先排序
2. 固定第一个数，用双指针找另外两个数
3. 注意去重：跳过重复的元素
时间复杂度: O(n^2)
空间复杂度: O(1) 不考虑结果数组
"""


class Solution:
    def threeSum(self, nums):
        """
        排序 + 双指针
        """
        nums.sort()
        n = len(nums)
        result = []
        
        for i in range(n - 2):
            # 跳过重复的第一个数
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            left, right = i + 1, n - 1
            
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                
                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    # 跳过重复的元素
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
        
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [-1, 0, 1, 2, -1, -4]
    print(f"输入: {nums1}")
    result1 = solution.threeSum(nums1)
    print(f"输出: {result1}")  # [[-1, -1, 2], [-1, 0, 1]]
    
    # 测试用例 2
    nums2 = [0, 1, 1]
    print(f"\n输入: {nums2}")
    result2 = solution.threeSum(nums2)
    print(f"输出: {result2}")  # []
    
    # 测试用例 3
    nums3 = [0, 0, 0]
    print(f"\n输入: {nums3}")
    result3 = solution.threeSum(nums3)
    print(f"输出: {result3}")  # [[0, 0, 0]]
