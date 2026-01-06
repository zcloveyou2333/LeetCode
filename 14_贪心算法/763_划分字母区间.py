# -*- coding: utf-8 -*-
"""
LeetCode 763. 划分字母区间

题目链接: https://leetcode.cn/problems/partition-labels/

难度: 中等
标签: 贪心, 哈希表, 双指针, 字符串

题目描述:
给你一个字符串 s 。我们要把这个字符串划分为尽可能多的片段，同一字母最多出现在一个片段中。

注意，划分结果需要满足：将所有片段连接后得到的字符串仍然是 s 。

返回一个表示每个字符串片段的长度的列表。

示例 1:
输入: s = "ababcbacadefegdehijhklij"
输出: [9,7,8]
解释:
划分结果为 "ababcbaca", "defegde", "hijhklij" 。
每个字母最多出现在一个片段中。
像 "ababcbacadefegde", "hijhklij" 这样的划分是错误的，因为划分的片段数较少。

示例 2:
输入: s = "eccbbbbdec"
输出: [10]

提示:
- 1 <= s.length <= 500
- s 仅由小写英文字母组成

核心思想:
贪心：先记录每个字符最后出现的位置，然后遍历字符串，维护当前片段的结束位置。
当到达当前片段的结束位置时，记录片段长度。
时间复杂度: O(n)
空间复杂度: O(1) - 字符集大小固定
"""


class Solution:
    def partitionLabels(self, s):
        """
        贪心算法
        """
        # 记录每个字符最后出现的位置
        last_occurrence = {}
        for i, char in enumerate(s):
            last_occurrence[char] = i
        
        result = []
        start = 0
        end = 0
        
        for i, char in enumerate(s):
            # 更新当前片段的结束位置
            end = max(end, last_occurrence[char])
            
            # 到达当前片段的结束位置
            if i == end:
                result.append(end - start + 1)
                start = i + 1
        
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    s1 = "ababcbacadefegdehijhklij"
    print(f"输入: s = \"{s1}\"")
    result1 = solution.partitionLabels(s1)
    print(f"输出: {result1}")  # [9, 7, 8]
    
    # 测试用例 2
    s2 = "eccbbbbdec"
    print(f"\n输入: s = \"{s2}\"")
    result2 = solution.partitionLabels(s2)
    print(f"输出: {result2}")  # [10]
