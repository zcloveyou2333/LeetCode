# -*- coding: utf-8 -*-
"""
LeetCode 056. 合并区间

题目链接: https://leetcode.cn/problems/merge-intervals/

难度: 中等
标签: 数组, 排序

题目描述:
以数组 intervals 表示若干个区间的集合，其中单个区间为 intervals[i] = [starti, endi] 。
请你合并所有重叠的区间，并返回 一个不重叠的区间数组，该数组需恰好覆盖输入中的所有区间 。

示例 1:
输入: intervals = [[1,3],[2,6],[8,10],[15,18]]
输出: [[1,6],[8,10],[15,18]]
解释: 区间 [1,3] 和 [2,6] 重叠, 将它们合并为 [1,6]。

示例 2:
输入: intervals = [[1,4],[4,5]]
输出: [[1,5]]
解释: 区间 [1,4] 和 [4,5] 可被视为重叠区间。

提示:
- 1 <= intervals.length <= 10^4
- intervals[i].length == 2
- 0 <= starti <= endi <= 10^4

核心思想:
1. 按区间左端点排序
2. 遍历区间，如果当前区间与结果中最后一个区间重叠，则合并；否则直接添加。
时间复杂度: O(n log n)
空间复杂度: O(1) 不考虑结果数组
"""


class Solution:
    def merge(self, intervals):
        """
        排序 + 合并
        """
        if not intervals:
            return []
        
        # 按左端点排序
        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]
        
        for current in intervals[1:]:
            last = merged[-1]
            # 如果当前区间与最后一个区间重叠，则合并
            if current[0] <= last[1]:
                last[1] = max(last[1], current[1])
            else:
                merged.append(current)
        
        return merged


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    intervals1 = [[1, 3], [2, 6], [8, 10], [15, 18]]
    print(f"输入: {intervals1}")
    result1 = solution.merge(intervals1)
    print(f"输出: {result1}")  # [[1, 6], [8, 10], [15, 18]]
    
    # 测试用例 2
    intervals2 = [[1, 4], [4, 5]]
    print(f"\n输入: {intervals2}")
    result2 = solution.merge(intervals2)
    print(f"输出: {result2}")  # [[1, 5]]
