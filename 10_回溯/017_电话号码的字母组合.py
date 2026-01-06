# -*- coding: utf-8 -*-
"""
LeetCode 017. 电话号码的字母组合

题目链接: https://leetcode.cn/problems/letter-combinations-of-a-phone-number/

难度: 中等
标签: 哈希表, 字符串, 回溯

题目描述:
给定一个仅包含数字 2-9 的字符串，返回所有它能表示的字母组合。答案可以按 任意顺序 返回。

给出数字到字母的映射如下（与电话按键相同）。注意 1 不对应任何字母。

示例 1:
输入: digits = "23"
输出: ["ad","ae","af","bd","be","bf","cd","ce","cf"]

示例 2:
输入: digits = ""
输出: []

示例 3:
输入: digits = "2"
输出: ["a","b","c"]

提示:
- 0 <= digits.length <= 4
- digits[i] 是范围 ['2', '9'] 的一个数字。

核心思想:
回溯：遍历每个数字，对于每个数字对应的字母，进行组合。
时间复杂度: O(4^n)，n是数字长度
空间复杂度: O(n)
"""


class Solution:
    def letterCombinations(self, digits):
        """
        回溯算法
        """
        if not digits:
            return []
        
        # 数字到字母的映射
        phone_map = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }
        
        result = []
        
        def backtrack(index, path):
            # 终止条件：路径长度等于数字长度
            if index == len(digits):
                result.append(''.join(path))
                return
            
            # 当前数字对应的字母
            letters = phone_map[digits[index]]
            
            for letter in letters:
                # 选择
                path.append(letter)
                # 递归
                backtrack(index + 1, path)
                # 撤销
                path.pop()
        
        backtrack(0, [])
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    digits1 = "23"
    print(f"输入: digits = \"{digits1}\"")
    result1 = solution.letterCombinations(digits1)
    print(f"输出: {result1}")
    
    # 测试用例 2
    digits2 = ""
    print(f"\n输入: digits = \"{digits2}\"")
    result2 = solution.letterCombinations(digits2)
    print(f"输出: {result2}")
    
    # 测试用例 3
    digits3 = "2"
    print(f"\n输入: digits = \"{digits3}\"")
    result3 = solution.letterCombinations(digits3)
    print(f"输出: {result3}")
