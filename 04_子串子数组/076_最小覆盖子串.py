# -*- coding: utf-8 -*-
"""
LeetCode 076. 最小覆盖子串

题目链接: https://leetcode.cn/problems/minimum-window-substring/

难度: 困难
标签: 哈希表, 字符串, 滑动窗口

题目描述:
给你一个字符串 s 、一个字符串 t 。返回 s 中涵盖 t 所有字符的最小子串。如果 s 中不存在涵盖 t 所有字符的子串，则返回空字符串 "" 。

注意：
- 对于 t 中重复字符，我们寻找的子字符串中该字符数量必须不少于 t 中该字符数量。
- 如果 s 中存在这样的子串，我们保证它是唯一的答案。

示例 1:
输入: s = "ADOBECODEBANC", t = "ABC"
输出: "BANC"
解释: 最小覆盖子串 "BANC" 包含来自字符串 t 的 'A'、'B' 和 'C'。

示例 2:
输入: s = "a", t = "a"
输出: "a"

示例 3:
输入: s = "a", t = "aa"
输出: ""
解释: t 中两个字符 'a' 均应包含在 s 的子串中，因此没有符合条件的子字符串，返回空字符串。

提示:
- m == s.length
- n == t.length
- 1 <= m, n <= 10^5
- s 和 t 由英文字母组成

核心思想:
滑动窗口：使用need字典记录需要的字符，valid记录满足条件的字符数。
右指针扩展窗口，当满足条件时，左指针收缩窗口找最小子串。
时间复杂度: O(m + n)
空间复杂度: O(m + n)
"""


class Solution:
    def minWindow(self, s, t):
        """
        滑动窗口
        """
        from collections import defaultdict
        
        need = defaultdict(int)
        window = defaultdict(int)
        
        # 统计t中字符需要的数量
        for char in t:
            need[char] += 1
        
        left = right = 0
        valid = 0  # 满足条件的字符数
        start = 0
        min_len = float('inf')
        
        while right < len(s):
            # 右移窗口
            char = s[right]
            right += 1
            
            if char in need:
                window[char] += 1
                if window[char] == need[char]:
                    valid += 1
            
            # 当满足条件时，收缩左边界
            while valid == len(need):
                # 更新最小子串
                if right - left < min_len:
                    start = left
                    min_len = right - left
                
                # 左移窗口
                d = s[left]
                left += 1
                
                if d in need:
                    if window[d] == need[d]:
                        valid -= 1
                    window[d] -= 1
        
        return "" if min_len == float('inf') else s[start:start + min_len]


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    s1, t1 = "ADOBECODEBANC", "ABC"
    print(f"输入: s = \"{s1}\", t = \"{t1}\"")
    result1 = solution.minWindow(s1, t1)
    print(f"输出: \"{result1}\"")  # "BANC"
    
    # 测试用例 2
    s2, t2 = "a", "a"
    print(f"\n输入: s = \"{s2}\", t = \"{t2}\"")
    result2 = solution.minWindow(s2, t2)
    print(f"输出: \"{result2}\"")  # "a"
    
    # 测试用例 3
    s3, t3 = "a", "aa"
    print(f"\n输入: s = \"{s3}\", t = \"{t3}\"")
    result3 = solution.minWindow(s3, t3)
    print(f"输出: \"{result3}\"")  # ""
