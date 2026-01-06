# -*- coding: utf-8 -*-
"""
LeetCode 032. 最长有效括号

题目链接: https://leetcode.cn/problems/longest-valid-parentheses/

难度: 困难
标签: 栈, 字符串, 动态规划

题目描述:
给你一个只包含 '(' 和 ')' 的字符串，找出最长有效（格式正确且连续）括号子串的长度。

示例 1:
输入: s = "(()"
输出: 2
解释: 最长有效括号子串是 "()"

示例 2:
输入: s = ")()())"
输出: 4
解释: 最长有效括号子串是 "()()"

示例 3:
输入: s = ""
输出: 0

提示:
- 0 <= s.length <= 3 * 10^4
- s[i] 为 '(' 或 ')'

核心思想:
动态规划：dp[i] 表示以s[i]结尾的最长有效括号长度。
如果 s[i] == ')'：
  - 如果 s[i-1] == '('：dp[i] = dp[i-2] + 2
  - 如果 s[i-1] == ')' 且 s[i-dp[i-1]-1] == '('：
    dp[i] = dp[i-1] + dp[i-dp[i-1]-2] + 2
时间复杂度: O(n)
空间复杂度: O(n)
"""


class Solution:
    def longestValidParentheses(self, s):
        """
        动态规划
        """
        n = len(s)
        if n < 2:
            return 0
        
        dp = [0] * n
        max_len = 0
        
        for i in range(1, n):
            if s[i] == ')':
                if s[i - 1] == '(':
                    # 情况1: ...()
                    dp[i] = (dp[i - 2] if i >= 2 else 0) + 2
                elif i - dp[i - 1] > 0 and s[i - dp[i - 1] - 1] == '(':
                    # 情况2: ...))
                    dp[i] = dp[i - 1] + (dp[i - dp[i - 1] - 2] if i - dp[i - 1] >= 2 else 0) + 2
                
                max_len = max(max_len, dp[i])
        
        return max_len
    
    def longestValidParenthesesStack(self, s):
        """
        栈方法
        """
        stack = [-1]  # 初始化为-1，用于处理边界情况
        max_len = 0
        
        for i, char in enumerate(s):
            if char == '(':
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    max_len = max(max_len, i - stack[-1])
        
        return max_len


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    s1 = "(()"
    print(f"输入: s = \"{s1}\"")
    result1 = solution.longestValidParentheses(s1)
    print(f"输出: {result1}")  # 2
    
    # 测试用例 2
    s2 = ")()())"
    print(f"\n输入: s = \"{s2}\"")
    result2 = solution.longestValidParentheses(s2)
    print(f"输出: {result2}")  # 4
    
    # 测试用例 3
    s3 = ""
    print(f"\n输入: s = \"{s3}\"")
    result3 = solution.longestValidParentheses(s3)
    print(f"输出: {result3}")  # 0
