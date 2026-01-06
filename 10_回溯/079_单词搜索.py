# -*- coding: utf-8 -*-
"""
LeetCode 079. 单词搜索

题目链接: https://leetcode.cn/problems/word-search/

难度: 中等
标签: 数组, 字符串, 回溯, 矩阵

题目描述:
给定一个 m x n 二维字符网格 board 和一个字符串单词 word 。如果 word 存在于网格中，返回 true ；否则，返回 false 。

单词必须按照字母顺序，通过相邻的单元格内的字母构成，其中"相邻"单元格是那些水平相邻或垂直相邻的单元格。同一个单元格内的字母不允许被重复使用。

示例 1:
输入: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"
输出: true

示例 2:
输入: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"
输出: true

示例 3:
输入: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"
输出: false

提示:
- m == board.length
- n = board[i].length
- 1 <= m, n <= 6
- 1 <= word.length <= 15
- board 和 word 仅由大小写英文字母组成

核心思想:
回溯 + DFS：从每个位置开始，尝试匹配单词的每个字符。
使用visited数组标记已访问的单元格，回溯时恢复状态。
时间复杂度: O(m * n * 4^L)，L是单词长度
空间复杂度: O(L)
"""


class Solution:
    def exist(self, board, word):
        """
        回溯 + DFS
        """
        m, n = len(board), len(board[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        def backtrack(i, j, index):
            # 终止条件：匹配完所有字符
            if index == len(word):
                return True
            
            # 边界检查和字符匹配检查
            if i < 0 or i >= m or j < 0 or j >= n:
                return False
            if board[i][j] != word[index]:
                return False
            
            # 标记为已访问（使用特殊字符）
            temp = board[i][j]
            board[i][j] = '#'
            
            # 四个方向搜索
            for di, dj in directions:
                if backtrack(i + di, j + dj, index + 1):
                    return True
            
            # 回溯：恢复状态
            board[i][j] = temp
            return False
        
        # 从每个位置开始尝试
        for i in range(m):
            for j in range(n):
                if backtrack(i, j, 0):
                    return True
        
        return False


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    board1 = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
    word1 = "ABCCED"
    print(f"输入: board = {board1}, word = \"{word1}\"")
    result1 = solution.exist([row[:] for row in board1], word1)
    print(f"输出: {result1}")  # True
    
    # 测试用例 2
    word2 = "SEE"
    print(f"\n输入: board = {board1}, word = \"{word2}\"")
    result2 = solution.exist([row[:] for row in board1], word2)
    print(f"输出: {result2}")  # True
