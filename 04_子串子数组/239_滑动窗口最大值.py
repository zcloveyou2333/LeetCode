# -*- coding: utf-8 -*-
"""
LeetCode 239. 滑动窗口最大值

题目链接: https://leetcode.cn/problems/sliding-window-maximum/

难度: 困难
标签: 队列, 数组, 滑动窗口, 单调队列, 堆（优先队列）

题目描述:
给你一个整数数组 nums，有一个大小为 k 的滑动窗口从数组的最左侧移动到数组的最右侧。你只可以看到在滑动窗口内的 k 个数字。滑动窗口每次只向右移动一位。

返回 滑动窗口中的最大值 。

示例 1:
输入: nums = [1,3,-1,-3,5,3,6,7], k = 3
输出: [3,3,5,5,6,7]
解释:
滑动窗口的位置                最大值
---------------               -----
[1  3  -1] -3  5  3  6  7       3
 1 [3  -1  -3] 5  3  6  7       3
 1  3 [-1  -3  5] 3  6  7       5
 1  3  -1 [-3  5  3] 6  7       5
 1  3  -1  -3 [5  3  6] 7       6
 1  3  -1  -3  5 [3  6  7]      7

示例 2:
输入: nums = [1], k = 1
输出: [1]

提示:
- 1 <= nums.length <= 10^5
- -10^4 <= nums[i] <= 10^4
- 1 <= k <= nums.length

核心思想:
单调队列：维护一个递减的双端队列，队头是当前窗口的最大值。
时间复杂度: O(n)
空间复杂度: O(k)
"""


class Solution:
    def maxSlidingWindow(self, nums, k):
        """
        单调队列解法
        """
        from collections import deque
        dq = deque()  # 存储索引，保持递减
        result = []
        
        for i in range(len(nums)):
            # 移除窗口外的元素
            while dq and dq[0] < i - k + 1:
                dq.popleft()
            
            # 维护单调递减队列
            while dq and nums[dq[-1]] < nums[i]:
                dq.pop()
            
            dq.append(i)
            
            # 当窗口大小达到k时，记录最大值
            if i >= k - 1:
                result.append(nums[dq[0]])
        
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    nums1 = [1, 3, -1, -3, 5, 3, 6, 7]
    k1 = 3
    print(f"输入: nums = {nums1}, k = {k1}")
    result1 = solution.maxSlidingWindow(nums1, k1)
    print(f"输出: {result1}")  # [3, 3, 5, 5, 6, 7]
    
    # 测试用例 2
    nums2 = [1]
    k2 = 1
    print(f"\n输入: nums = {nums2}, k = {k2}")
    result2 = solution.maxSlidingWindow(nums2, k2)
    print(f"输出: {result2}")  # [1]
