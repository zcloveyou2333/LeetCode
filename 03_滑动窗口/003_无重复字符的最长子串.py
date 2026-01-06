# -*- coding: utf-8 -*-
"""
LeetCode 003. 无重复字符的最长子串

题目链接: https://leetcode.cn/problems/longest-substring-without-repeating-characters/

难度: 中等
标签: 哈希表, 字符串, 滑动窗口

题目描述:
给定一个字符串 s ，请你找出其中不含有重复字符的 最长子串 的长度。

示例 1:
输入: s = "abcabcbb"
输出: 3
解释: 因为无重复字符的最长子串是 "abc"，所以其长度为 3。

示例 2:
输入: s = "bbbbb"
输出: 1
解释: 因为无重复字符的最长子串是 "b"，所以其长度为 1。

示例 3:
输入: s = "pwwkew"
输出: 3
解释: 因为无重复字符的最长子串是 "wke"，所以其长度为 3。
     请注意，你的答案必须是 子串 的长度，"pwke" 是一个子序列，不是子串。

提示:
- 0 <= s.length <= 5 * 10^4
- s 由英文字母、数字、符号和空格组成

核心思想:
滑动窗口：使用哈希表记录字符最后出现的位置，当遇到重复字符时，移动左边界。
时间复杂度: O(n)
空间复杂度: O(min(m, n))，m是字符集大小
"""


class Solution:
    def lengthOfLongestSubstring(self, s):
        """
        滑动窗口 + 哈希表
        """
        char_map = {}  # 记录字符最后出现的位置
        left = 0
        max_length = 0
        
        for right in range(len(s)):
            # 如果字符已存在且在当前窗口内，移动左边界
            if s[right] in char_map and char_map[s[right]] >= left:
                left = char_map[s[right]] + 1
            
            char_map[s[right]] = right
            max_length = max(max_length, right - left + 1)
        
        return max_length


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    s1 = "abcabcbb"
    print(f"输入: s = \"{s1}\"")
    result1 = solution.lengthOfLongestSubstring(s1)
    print(f"输出: {result1}")  # 3
    
    # 测试用例 2
    s2 = "bbbbb"
    print(f"\n输入: s = \"{s2}\"")
    result2 = solution.lengthOfLongestSubstring(s2)
    print(f"输出: {result2}")  # 1
    
    # 测试用例 3
    s3 = "pwwkew"
    print(f"\n输入: s = \"{s3}\"")
    result3 = solution.lengthOfLongestSubstring(s3)
    print(f"输出: {result3}")  # 3
