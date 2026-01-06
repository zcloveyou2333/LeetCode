# -*- coding: utf-8 -*-
"""
LeetCode 215. 数组中的第K个最大元素

题目链接: https://leetcode.cn/problems/kth-largest-element-in-an-array/

难度: 中等
标签: 数组, 分治, 快速选择, 排序, 堆（优先队列）

题目描述:
给定整数数组 nums 和整数 k，请返回数组中第 k 个最大的元素。

请注意，你需要找的是数组排序后的第 k 个最大的元素，而不是第 k 个不同的元素。

你必须设计并实现时间复杂度为 O(n) 的算法解决此问题。

示例 1:
输入: [3,2,1,5,6,4], k = 2
输出: 5

示例 2:
输入: [3,2,3,1,2,4,5,5,6], k = 4
输出: 4

提示:
- 1 <= k <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4

核心思想:
方法1: 小顶堆 - 维护大小为k的小顶堆，堆顶就是第k大的元素
方法2: 快速选择 - 类似快排的partition
时间复杂度: O(n log k) 堆 / O(n) 快速选择
空间复杂度: O(k) 堆 / O(1) 快速选择
"""


class Solution:
    def findKthLargest(self, nums, k):
        """
        小顶堆方法
        """
        import heapq
        
        heap = []
        for num in nums:
            if len(heap) < k:
                heapq.heappush(heap, num)
            elif num > heap[0]:
                heapq.heapreplace(heap, num)
        
        return heap[0]
    
    def findKthLargestQuickSelect(self, nums, k):
        """
        快速选择方法
        """
        def partition(left, right, pivot_index):
            pivot = nums[pivot_index]
            # 将pivot移到末尾
            nums[pivot_index], nums[right] = nums[right], nums[pivot_index]
            
            store_index = left
            for i in range(left, right):
                if nums[i] < pivot:
                    nums[store_index], nums[i] = nums[i], nums[store_index]
                    store_index += 1
            
            nums[right], nums[store_index] = nums[store_index], nums[right]
            return store_index
        
        def select(left, right, k_smallest):
            if left == right:
                return nums[left]
            
            pivot_index = partition(left, right, (left + right) // 2)
            
            if k_smallest == pivot_index:
                return nums[k_smallest]
            elif k_smallest < pivot_index:
                return select(left, pivot_index - 1, k_smallest)
            else:
                return select(pivot_index + 1, right, k_smallest)
        
        return select(0, len(nums) - 1, len(nums) - k)


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [3, 2, 1, 5, 6, 4]
    k1 = 2
    print(f"输入: nums = {nums1}, k = {k1}")
    result1 = solution.findKthLargest(nums1, k1)
    print(f"输出: {result1}")  # 5
    
    # 测试用例 2
    nums2 = [3, 2, 3, 1, 2, 4, 5, 5, 6]
    k2 = 4
    print(f"\n输入: nums = {nums2}, k = {k2}")
    result2 = solution.findKthLargest(nums2, k2)
    print(f"输出: {result2}")  # 4
