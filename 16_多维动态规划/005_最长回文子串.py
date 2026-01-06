# -*- coding: utf-8 -*-
"""
LeetCode 005. 最长回文子串

题目链接: https://leetcode.cn/problems/longest-palindromic-substring/

难度: 中等
标签: 字符串, 动态规划

题目描述:
给你一个字符串 s，找到 s 中最长的回文子串。

如果字符串的反序与原始字符串相同，则该字符串称为回文字符串。

示例 1:
输入: s = "babad"
输出: "bab"
解释: "aba" 同样是符合题意的答案。

示例 2:
输入: s = "cbbd"
输出: "bb"

提示:
- 1 <= s.length <= 1000
- s 仅由数字和英文字母组成

核心思想:
动态规划：dp[i][j] 表示 s[i:j+1] 是否是回文串。
dp[i][j] = (s[i] == s[j]) and dp[i+1][j-1]
时间复杂度: O(n^2)
空间复杂度: O(n^2) 可以优化到O(1)使用中心扩展
"""


class Solution:
    def longestPalindrome(self, s):
        """
        动态规划
        """
        n = len(s)
        if n < 2:
            return s
        
        dp = [[False] * n for _ in range(n)]
        start = 0
        max_len = 1
        
        # 单个字符都是回文
        for i in range(n):
            dp[i][i] = True
        
        # 填充dp数组
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                
                if s[i] == s[j]:
                    if length == 2:
                        dp[i][j] = True
                    else:
                        dp[i][j] = dp[i + 1][j - 1]
                    
                    if dp[i][j] and length > max_len:
                        max_len = length
                        start = i
        
        return s[start:start + max_len]
    
    def longestPalindromeExpand(self, s):
        """
        中心扩展法（空间优化）
        """
        def expand_around_center(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return s[left + 1:right]
        
        longest = ""
        for i in range(len(s)):
            # 奇数长度
            palindrome1 = expand_around_center(i, i)
            # 偶数长度
            palindrome2 = expand_around_center(i, i + 1)
            
            longest = max(longest, palindrome1, palindrome2, key=len)
        
        return longest


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    s1 = "babad"
    print(f"输入: s = \"{s1}\"")
    result1 = solution.longestPalindrome(s1)
    print(f"输出: \"{result1}\"")  # "bab" 或 "aba"
    
    # 测试用例 2
    s2 = "cbbd"
    print(f"\n输入: s = \"{s2}\"")
    result2 = solution.longestPalindrome(s2)
    print(f"输出: \"{result2}\"")  # "bb"
