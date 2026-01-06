# -*- coding: utf-8 -*-
"""
LeetCode 045. 跳跃游戏II

题目链接: https://leetcode.cn/problems/jump-game-ii/

难度: 中等
标签: 贪心, 数组, 动态规划

题目描述:
给你一个非负整数数组 nums ，你最初位于数组的第一个位置。

数组中的每个元素代表你在该位置可以跳跃的最大长度。

你的目标是使用最少的跳跃次数到达数组的最后一个位置。

假设你总是可以到达数组的最后一个位置。

示例 1:
输入: nums = [2,3,1,1,4]
输出: 2
解释: 跳到最后一个位置的最小跳跃数是 2。
     从下标为 0 跳到下标为 1 的位置，跳 1 步，然后跳 3 步到达数组的最后一个位置。

示例 2:
输入: nums = [2,3,0,1,4]
输出: 2

提示:
- 1 <= nums.length <= 10^4
- 0 <= nums[i] <= 1000
- 题目保证可以到达 nums[n-1]

核心思想:
贪心：维护当前能到达的最远位置和下一步能到达的最远位置。
当到达当前步的最远位置时，步数+1，更新当前步的最远位置为下一步的最远位置。
时间复杂度: O(n)
空间复杂度: O(1)
"""


class Solution:
    def jump(self, nums):
        """
        贪心算法
        """
        n = len(nums)
        if n <= 1:
            return 0
        
        jumps = 0
        current_end = 0  # 当前步能到达的最远位置
        farthest = 0      # 下一步能到达的最远位置
        
        for i in range(n - 1):
            # 更新下一步能到达的最远位置
            farthest = max(farthest, i + nums[i])
            
            # 到达当前步的最远位置，需要再跳一步
            if i == current_end:
                jumps += 1
                current_end = farthest
        
        return jumps


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [2, 3, 1, 1, 4]
    print(f"输入: {nums1}")
    result1 = solution.jump(nums1)
    print(f"输出: {result1}")  # 2
    
    # 测试用例 2
    nums2 = [2, 3, 0, 1, 4]
    print(f"\n输入: {nums2}")
    result2 = solution.jump(nums2)
    print(f"输出: {result2}")  # 2
