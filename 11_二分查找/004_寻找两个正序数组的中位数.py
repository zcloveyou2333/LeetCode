# -*- coding: utf-8 -*-
"""
LeetCode 004. 寻找两个正序数组的中位数

题目链接: https://leetcode.cn/problems/median-of-two-sorted-arrays/

难度: 困难
标签: 数组, 二分查找, 分治

题目描述:
给定两个大小分别为 m 和 n 的正序（从小到大）数组 nums1 和 nums2。请你找出并返回这两个正序数组的 中位数 。

算法的时间复杂度应该为 O(log (m+n)) 。

示例 1:
输入: nums1 = [1,3], nums2 = [2]
输出: 2.00000
解释: 合并数组 = [1,2,3] ，中位数 2

示例 2:
输入: nums1 = [1,2], nums2 = [3,4]
输出: 2.50000
解释: 合并数组 = [1,2,3,4] ，中位数 (2 + 3) / 2 = 2.5

提示:
- nums1.length == m
- nums2.length == n
- 0 <= m <= 1000
- 0 <= n <= 1000
- 1 <= m + n <= 2000
- -10^6 <= nums1[i], nums2[i] <= 10^6

核心思想:
二分查找：将问题转化为找第k小的数。
在两个数组中分别找第k/2小的数，比较大小，排除较小的一半。
时间复杂度: O(log(m + n))
空间复杂度: O(1)
"""


class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        """
        二分查找：找第k小的数
        """
        def find_kth(i, j, k):
            """
            在nums1[i:]和nums2[j:]中找第k小的数
            """
            # 确保nums1较短
            if len(nums1) - i > len(nums2) - j:
                return find_kth(j, i, k)
            
            # nums1为空
            if i >= len(nums1):
                return nums2[j + k - 1]
            
            # 找第1小的数
            if k == 1:
                return min(nums1[i], nums2[j])
            
            # 在两个数组中分别取第k/2小的数
            si = min(i + k // 2, len(nums1))
            sj = j + k - k // 2
            
            if nums1[si - 1] < nums2[sj - 1]:
                return find_kth(si, j, k - (si - i))
            else:
                return find_kth(i, sj, k - (sj - j))
        
        m, n = len(nums1), len(nums2)
        total = m + n
        
        if total % 2 == 1:
            # 奇数个元素，找中间那个
            return find_kth(0, 0, (total + 1) // 2)
        else:
            # 偶数个元素，找中间两个的平均值
            left = find_kth(0, 0, total // 2)
            right = find_kth(0, 0, total // 2 + 1)
            return (left + right) / 2.0


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1_1 = [1, 3]
    nums2_1 = [2]
    print(f"输入: nums1 = {nums1_1}, nums2 = {nums2_1}")
    result1 = solution.findMedianSortedArrays(nums1_1, nums2_1)
    print(f"输出: {result1}")  # 2.0
    
    # 测试用例 2
    nums1_2 = [1, 2]
    nums2_2 = [3, 4]
    print(f"\n输入: nums1 = {nums1_2}, nums2 = {nums2_2}")
    result2 = solution.findMedianSortedArrays(nums1_2, nums2_2)
    print(f"输出: {result2}")  # 2.5
