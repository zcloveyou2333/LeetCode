# -*- coding: utf-8 -*-
"""
LeetCode 131. 分割回文串

题目链接: https://leetcode.cn/problems/palindrome-partitioning/

难度: 中等
标签: 字符串, 动态规划, 回溯

题目描述:
给你一个字符串 s，请你将 s 分割成一些子串，使每个子串都是 回文串 。返回 s 所有可能的分割方案。

示例 1:
输入: s = "aab"
输出: [["a","a","b"],["aa","b"]]

示例 2:
输入: s = "a"
输出: [["a"]]

提示:
- 1 <= s.length <= 16
- s 仅由小写英文字母组成

核心思想:
回溯：尝试所有可能的分割方式。
对于每个位置，尝试所有可能的回文子串，然后递归处理剩余部分。
时间复杂度: O(2^n * n)
空间复杂度: O(n)
"""


class Solution:
    def partition(self, s):
        """
        回溯算法
        """
        result = []
        
        def is_palindrome(left, right):
            """判断s[left:right+1]是否是回文"""
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True
        
        def backtrack(start, path):
            # 终止条件：处理完所有字符
            if start == len(s):
                result.append(path[:])
                return
            
            # 尝试所有可能的回文子串
            for end in range(start, len(s)):
                if is_palindrome(start, end):
                    # 选择
                    path.append(s[start:end + 1])
                    # 递归
                    backtrack(end + 1, path)
                    # 撤销
                    path.pop()
        
        backtrack(0, [])
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    s1 = "aab"
    print(f"输入: s = \"{s1}\"")
    result1 = solution.partition(s1)
    print(f"输出: {result1}")
    
    # 测试用例 2
    s2 = "a"
    print(f"\n输入: s = \"{s2}\"")
    result2 = solution.partition(s2)
    print(f"输出: {result2}")
