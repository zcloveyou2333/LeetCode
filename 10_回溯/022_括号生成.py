# -*- coding: utf-8 -*-
"""
LeetCode 022. 括号生成

题目链接: https://leetcode.cn/problems/generate-parentheses/

难度: 中等
标签: 字符串, 动态规划, 回溯

题目描述:
数字 n 代表生成括号的对数，请你设计一个函数，用于能够生成所有可能的并且 有效的 括号组合。

示例 1:
输入: n = 3
输出: ["((()))","(()())","(())()","()(())","()()()"]

示例 2:
输入: n = 1
输出: ["()"]

提示:
- 1 <= n <= 8

核心思想:
回溯：使用左括号和右括号的数量来控制。
- 左括号数 < n：可以添加左括号
- 右括号数 < 左括号数：可以添加右括号
时间复杂度: O(4^n / sqrt(n))
空间复杂度: O(n)
"""


class Solution:
    def generateParenthesis(self, n):
        """
        回溯算法
        """
        result = []
        
        def backtrack(path, left, right):
            # 终止条件：左右括号都用完
            if len(path) == 2 * n:
                result.append(''.join(path))
                return
            
            # 可以添加左括号
            if left < n:
                path.append('(')
                backtrack(path, left + 1, right)
                path.pop()
            
            # 可以添加右括号（右括号数必须小于左括号数）
            if right < left:
                path.append(')')
                backtrack(path, left, right + 1)
                path.pop()
        
        backtrack([], 0, 0)
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    n1 = 3
    print(f"输入: n = {n1}")
    result1 = solution.generateParenthesis(n1)
    print(f"输出: {result1}")
    
    # 测试用例 2
    n2 = 1
    print(f"\n输入: n = {n2}")
    result2 = solution.generateParenthesis(n2)
    print(f"输出: {result2}")
