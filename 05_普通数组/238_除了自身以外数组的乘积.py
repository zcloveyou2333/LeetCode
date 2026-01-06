# -*- coding: utf-8 -*-
"""
LeetCode 238. 除了自身以外数组的乘积

题目链接: https://leetcode.cn/problems/product-of-array-except-self/

难度: 中等
标签: 数组, 前缀和

题目描述:
给你一个整数数组 nums，返回 数组 answer ，其中 answer[i] 等于 nums 中除 nums[i] 之外其余各元素的乘积 。

题目数据 保证 数组 nums之中任意元素的全部前缀元素和后缀的乘积都在  32 位 整数范围内。

请 不要使用除法，且在 O(n) 时间复杂度内完成此题。

示例 1:
输入: nums = [1,2,3,4]
输出: [24,12,8,6]

示例 2:
输入: nums = [-1,1,0,-3,3]
输出: [0,0,9,0,0]

提示:
- 2 <= nums.length <= 10^5
- -30 <= nums[i] <= 30
- 保证 数组 nums之中任意元素的全部前缀元素和后缀的乘积都在  32 位 整数范围内

核心思想:
使用左右乘积列表：answer[i] = left[i] * right[i]
其中left[i]是i左侧所有元素的乘积，right[i]是i右侧所有元素的乘积。
可以优化为只使用一个数组，先计算左乘积，再计算右乘积。
时间复杂度: O(n)
空间复杂度: O(1) 不考虑结果数组
"""


class Solution:
    def productExceptSelf(self, nums):
        """
        左右乘积列表（空间优化）
        """
        n = len(nums)
        answer = [1] * n
        
        # 先计算左乘积
        for i in range(1, n):
            answer[i] = answer[i - 1] * nums[i - 1]
        
        # 再计算右乘积，同时更新结果
        right = 1
        for i in range(n - 1, -1, -1):
            answer[i] *= right
            right *= nums[i]
        
        return answer


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 2, 3, 4]
    print(f"输入: {nums1}")
    result1 = solution.productExceptSelf(nums1)
    print(f"输出: {result1}")  # [24, 12, 8, 6]
    
    # 测试用例 2
    nums2 = [-1, 1, 0, -3, 3]
    print(f"\n输入: {nums2}")
    result2 = solution.productExceptSelf(nums2)
    print(f"输出: {result2}")  # [0, 0, 9, 0, 0]
