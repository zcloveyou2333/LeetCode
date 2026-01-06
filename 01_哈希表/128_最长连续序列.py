# -*- coding: utf-8 -*-
"""
LeetCode 128. 最长连续序列

题目链接: https://leetcode.cn/problems/longest-consecutive-sequence/

难度: 中等
标签: 并查集, 数组, 哈希表

题目描述:
给定一个未排序的整数数组 nums ，找出数字连续的最长序列（不要求序列元素在原数组中连续）的长度。

请你设计并实现时间复杂度为 O(n) 的算法解决此问题。

示例 1:
输入: nums = [100,4,200,1,3,2]
输出: 4
解释: 最长数字连续序列是 [1, 2, 3, 4]。它的长度为 4。

示例 2:
输入: nums = [0,3,7,2,5,8,4,6,0,1]
输出: 9

提示:
- 0 <= nums.length <= 10^5
- -10^9 <= nums[i] <= 10^9

核心思想:
1. 将所有数字加入set中
2. 遍历数组，对于每个数字，如果它是连续序列的起点（即num-1不在set中），则从它开始向后查找连续序列
3. 记录最长的连续序列长度
时间复杂度: O(n) - 每个数字最多被访问两次
空间复杂度: O(n)
"""


class Solution:
    def longestConsecutive(self, nums):
        """
        哈希集合解法
        """
        if not nums:
            return 0
        
        num_set = set(nums)
        max_length = 0
        
        for num in num_set:
            # 只从连续序列的起点开始计算
            if num - 1 not in num_set:
                current_num = num
                current_length = 1
                
                # 向后查找连续序列
                while current_num + 1 in num_set:
                    current_num += 1
                    current_length += 1
                
                max_length = max(max_length, current_length)
        
        return max_length


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [100, 4, 200, 1, 3, 2]
    print(f"输入: {nums1}")
    result1 = solution.longestConsecutive(nums1)
    print(f"输出: {result1}")  # 4
    
    # 测试用例 2
    nums2 = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    print(f"\n输入: {nums2}")
    result2 = solution.longestConsecutive(nums2)
    print(f"输出: {result2}")  # 9
    
    # 测试用例 3
    nums3 = []
    print(f"\n输入: {nums3}")
    result3 = solution.longestConsecutive(nums3)
    print(f"输出: {result3}")  # 0
