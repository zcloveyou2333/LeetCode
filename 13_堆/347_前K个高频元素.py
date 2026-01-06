# -*- coding: utf-8 -*-
"""
LeetCode 347. 前K个高频元素

题目链接: https://leetcode.cn/problems/top-k-frequent-elements/

难度: 中等
标签: 数组, 哈希表, 分治, 桶排序, 计数, 快速选择, 排序, 堆（优先队列）

题目描述:
给你一个整数数组 nums 和一个整数 k ，请你返回其中出现频率前 k 高的元素。你可以按 任意顺序 返回答案。

示例 1:
输入: nums = [1,1,1,2,2,3], k = 2
输出: [1,2]

示例 2:
输入: nums = [1], k = 1
输出: [1]

提示:
- 1 <= nums.length <= 10^5
- k 的取值范围是 [1, 数组中不相同的元素的个数]
- 题目数据保证答案唯一，换句话说，数组中前 k 个高频元素的集合是唯一的

核心思想:
哈希表统计频率 + 小顶堆：维护大小为k的小顶堆，堆中存储(频率, 元素)。
时间复杂度: O(n log k)
空间复杂度: O(n)
"""


class Solution:
    def topKFrequent(self, nums, k):
        """
        哈希表 + 小顶堆
        """
        from collections import Counter
        import heapq
        
        # 统计频率
        count = Counter(nums)
        
        # 使用小顶堆维护前k个高频元素
        heap = []
        for num, freq in count.items():
            if len(heap) < k:
                heapq.heappush(heap, (freq, num))
            elif freq > heap[0][0]:
                heapq.heapreplace(heap, (freq, num))
        
        return [num for freq, num in heap]


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 1, 1, 2, 2, 3]
    k1 = 2
    print(f"输入: nums = {nums1}, k = {k1}")
    result1 = solution.topKFrequent(nums1, k1)
    print(f"输出: {result1}")  # [1, 2]
    
    # 测试用例 2
    nums2 = [1]
    k2 = 1
    print(f"\n输入: nums = {nums2}, k = {k2}")
    result2 = solution.topKFrequent(nums2, k2)
    print(f"输出: {result2}")  # [1]
