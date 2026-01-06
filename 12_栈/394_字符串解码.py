# -*- coding: utf-8 -*-
"""
LeetCode 394. 字符串解码

题目链接: https://leetcode.cn/problems/decode-string/

难度: 中等
标签: 栈, 递归, 字符串

题目描述:
给定一个经过编码的字符串，返回它解码后的字符串。

编码规则为: k[encoded_string]，表示其中方括号内部的 encoded_string 正好重复 k 次。注意 k 保证为正整数。

你可以认为输入字符串总是有效的；输入字符串中没有额外的空格，且输入的方括号总是符合格式要求的。

此外，你可以认为原始数据不包含数字，所有的数字只表示重复的次数 k ，例如不会出现像 3a 或 2[4] 的输入。

示例 1:
输入: s = "3[a]2[bc]"
输出: "aaabcbc"

示例 2:
输入: s = "3[a2[c]]"
输出: "accaccacc"

示例 3:
输入: s = "2[abc]3[cd]ef"
输出: "abcabccdcdcdef"

提示:
- 1 <= s.length <= 30
- s 由小写英文字母、数字和方括号 '[]' 组成
- s 保证是一个 有效 的输入。
- s 中所有整数的取值范围为 [1, 300]

核心思想:
使用栈：遇到数字、字母、'['入栈，遇到']'出栈直到遇到'['，然后重复。
时间复杂度: O(n)
空间复杂度: O(n)
"""


class Solution:
    def decodeString(self, s):
        """
        栈解法
        """
        stack = []
        
        for char in s:
            if char != ']':
                stack.append(char)
            else:
                # 出栈直到遇到'['
                sub_str = ''
                while stack[-1] != '[':
                    sub_str = stack.pop() + sub_str
                stack.pop()  # 弹出'['
                
                # 获取数字
                num_str = ''
                while stack and stack[-1].isdigit():
                    num_str = stack.pop() + num_str
                num = int(num_str)
                
                # 重复字符串并入栈
                stack.append(sub_str * num)
        
        return ''.join(stack)


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    s1 = "3[a]2[bc]"
    print(f"输入: s = \"{s1}\"")
    result1 = solution.decodeString(s1)
    print(f"输出: \"{result1}\"")  # "aaabcbc"
    
    # 测试用例 2
    s2 = "3[a2[c]]"
    print(f"\n输入: s = \"{s2}\"")
    result2 = solution.decodeString(s2)
    print(f"输出: \"{result2}\"")  # "accaccacc"
