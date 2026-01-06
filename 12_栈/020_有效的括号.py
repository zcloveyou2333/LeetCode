# -*- coding: utf-8 -*-
"""
LeetCode 020. 有效的括号

题目链接: https://leetcode.cn/problems/valid-parentheses/

难度: 简单
标签: 栈, 字符串

题目描述:
给定一个只包括 '('，')'，'{'，'}'，'['，']' 的字符串 s ，判断字符串是否有效。

有效字符串需满足：
1. 左括号必须用相同类型的右括号闭合。
2. 左括号必须以正确的顺序闭合。
3. 每个右括号都有一个对应的相同类型的左括号。

示例 1:
输入: s = "()"
输出: true

示例 2:
输入: s = "()[]{}"
输出: true

示例 3:
输入: s = "(]"
输出: false

提示:
- 1 <= s.length <= 10^4
- s 仅由括号 '()[]{}' 组成

核心思想:
使用栈：遇到左括号入栈，遇到右括号检查是否与栈顶匹配。
时间复杂度: O(n)
空间复杂度: O(n)
"""


class Solution:
    def isValid(self, s):
        """
        栈解法
        """
        stack = []
        mapping = {')': '(', '}': '{', ']': '['}
        
        for char in s:
            if char in mapping:
                # 右括号：检查是否匹配
                if not stack or stack.pop() != mapping[char]:
                    return False
            else:
                # 左括号：入栈
                stack.append(char)
        
        return len(stack) == 0


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    s1 = "()"
    print(f"输入: s = \"{s1}\"")
    result1 = solution.isValid(s1)
    print(f"输出: {result1}")  # True
    
    # 测试用例 2
    s2 = "()[]{}"
    print(f"\n输入: s = \"{s2}\"")
    result2 = solution.isValid(s2)
    print(f"输出: {result2}")  # True
    
    # 测试用例 3
    s3 = "(]"
    print(f"\n输入: s = \"{s3}\"")
    result3 = solution.isValid(s3)
    print(f"输出: {result3}")  # False
