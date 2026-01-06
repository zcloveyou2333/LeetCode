# -*- coding: utf-8 -*-
"""
LeetCode 072. 编辑距离

题目链接: https://leetcode.cn/problems/edit-distance/

难度: 中等
标签: 字符串, 动态规划

题目描述:
给你两个单词 word1 和 word2， 请返回将 word1 转换成 word2 所使用的最少操作数  。

你可以对一个单词进行如下三种操作：
- 插入一个字符
- 删除一个字符
- 替换一个字符

示例 1:
输入: word1 = "horse", word2 = "ros"
输出: 3
解释:
horse -> rorse (将 'h' 替换为 'r')
rorse -> rose (删除 'r')
rose -> ros (删除 'e')

示例 2:
输入: word1 = "intention", word2 = "execution"
输出: 5
解释:
intention -> inention (删除 't')
inention -> enention (将 'i' 替换为 'e')
enention -> exention (将 'n' 替换为 'x')
exention -> exection (将 'n' 替换为 'c')
exection -> execution (插入 'u')

提示:
- 0 <= word1.length, word2.length <= 500
- word1 和 word2 由小写英文字母组成

核心思想:
动态规划：dp[i][j] 表示 word1[0:i] 转换成 word2[0:j] 的最少操作数。
如果 word1[i-1] == word2[j-1]: dp[i][j] = dp[i-1][j-1]
否则: dp[i][j] = min(插入, 删除, 替换) + 1
时间复杂度: O(m * n)
空间复杂度: O(m * n) 可以优化到O(min(m, n))
"""


class Solution:
    def minDistance(self, word1, word2):
        """
        动态规划
        """
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        # 初始化：空字符串转换
        for i in range(m + 1):
            dp[i][0] = i  # word1删除i个字符
        for j in range(n + 1):
            dp[0][j] = j  # word1插入j个字符
        
        # 填充dp数组
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    # 三种操作：插入、删除、替换
                    dp[i][j] = min(
                        dp[i][j - 1] + 1,      # 插入
                        dp[i - 1][j] + 1,      # 删除
                        dp[i - 1][j - 1] + 1   # 替换
                    )
        
        return dp[m][n]


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    word1_1, word2_1 = "horse", "ros"
    print(f"输入: word1 = \"{word1_1}\", word2 = \"{word2_1}\"")
    result1 = solution.minDistance(word1_1, word2_1)
    print(f"输出: {result1}")  # 3
    
    # 测试用例 2
    word1_2, word2_2 = "intention", "execution"
    print(f"\n输入: word1 = \"{word1_2}\", word2 = \"{word2_2}\"")
    result2 = solution.minDistance(word1_2, word2_2)
    print(f"输出: {result2}")  # 5
