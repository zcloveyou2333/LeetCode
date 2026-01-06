# -*- coding: utf-8 -*-
"""
LeetCode 560. 和为K的子数组

题目链接: https://leetcode.cn/problems/subarray-sum-equals-k/

难度: 中等
标签: 数组, 哈希表, 前缀和

题目描述:
给你一个整数数组 nums 和一个整数 k ，请你统计并返回 该数组中和为 k 的子数组的个数 。

子数组是数组中元素的连续非空序列。

示例 1:
输入: nums = [1,1,1], k = 2
输出: 2

示例 2:
输入: nums = [1,2,3], k = 3
输出: 2

提示:
- 1 <= nums.length <= 2 * 10^4
- -1000 <= nums[i] <= 1000
- -10^7 <= k <= 10^7

核心思想:
前缀和 + 哈希表：prefixSum[j] - prefixSum[i] = k → prefixSum[i] = prefixSum[j] - k
使用哈希表记录前缀和出现的次数。
时间复杂度: O(n)
空间复杂度: O(n)
"""


class Solution:
    def subarraySum(self, nums, k):
        """
        前缀和 + 哈希表
        """
        from collections import defaultdict
        prefix_sum = 0
        count = 0
        prefix_map = defaultdict(int)
        prefix_map[0] = 1  # 前缀和为0出现1次（空子数组）
        
        for num in nums:
            prefix_sum += num
            # 查找 prefix_sum - k 是否出现过
            if prefix_sum - k in prefix_map:
                count += prefix_map[prefix_sum - k]
            prefix_map[prefix_sum] += 1
        
        return count


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 1, 1]
    k1 = 2
    print(f"输入: nums = {nums1}, k = {k1}")
    result1 = solution.subarraySum(nums1, k1)
    print(f"输出: {result1}")  # 2
    
    # 测试用例 2
    nums2 = [1, 2, 3]
    k2 = 3
    print(f"\n输入: nums = {nums2}, k = {k2}")
    result2 = solution.subarraySum(nums2, k2)
    print(f"输出: {result2}")  # 2
