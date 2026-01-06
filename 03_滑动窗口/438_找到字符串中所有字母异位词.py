# -*- coding: utf-8 -*-
"""
LeetCode 438. 找到字符串中所有字母异位词

题目链接: https://leetcode.cn/problems/find-all-anagrams-in-a-string/

难度: 中等
标签: 哈希表, 字符串, 滑动窗口

题目描述:
给定两个字符串 s 和 p，找到 s 中所有 p 的 异位词 的子串，返回这些子串的起始索引。不考虑答案输出的顺序。

异位词 指由相同字母重排列形成的字符串（包括相同的字符串）。

示例 1:
输入: s = "cbaebabacd", p = "abc"
输出: [0,6]
解释:
起始索引等于 0 的子串是 "cba", 它是 "abc" 的异位词。
起始索引等于 6 的子串是 "bac", 它是 "abc" 的异位词。

示例 2:
输入: s = "abab", p = "ab"
输出: [0,1,2]
解释:
起始索引等于 0 的子串是 "ab", 它是 "ab" 的异位词。
起始索引等于 1 的子串是 "ba", 它是 "ab" 的异位词。
起始索引等于 2 的子串是 "ab", 它是 "ab" 的异位词。

提示:
- 1 <= s.length, p.length <= 3 * 10^4
- s 和 p 仅包含小写字母

核心思想:
滑动窗口 + 字符计数：维护一个固定大小的窗口，比较窗口内字符计数与p的字符计数是否相同。
时间复杂度: O(n)
空间复杂度: O(1) - 字符集大小固定
"""


class Solution:
    def findAnagrams(self, s, p):
        """
        滑动窗口 + 字符计数
        """
        if len(s) < len(p):
            return []
        
        result = []
        p_count = [0] * 26
        window_count = [0] * 26
        
        # 统计p的字符频率
        for char in p:
            p_count[ord(char) - ord('a')] += 1
        
        # 初始化窗口
        for i in range(len(p)):
            window_count[ord(s[i]) - ord('a')] += 1
        
        if window_count == p_count:
            result.append(0)
        
        # 滑动窗口
        for i in range(len(p), len(s)):
            # 移除左边界字符
            window_count[ord(s[i - len(p)]) - ord('a')] -= 1
            # 添加右边界字符
            window_count[ord(s[i]) - ord('a')] += 1
            
            if window_count == p_count:
                result.append(i - len(p) + 1)
        
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    s1, p1 = "cbaebabacd", "abc"
    print(f"输入: s = \"{s1}\", p = \"{p1}\"")
    result1 = solution.findAnagrams(s1, p1)
    print(f"输出: {result1}")  # [0, 6]
    
    # 测试用例 2
    s2, p2 = "abab", "ab"
    print(f"\n输入: s = \"{s2}\", p = \"{p2}\"")
    result2 = solution.findAnagrams(s2, p2)
    print(f"输出: {result2}")  # [0, 1, 2]
