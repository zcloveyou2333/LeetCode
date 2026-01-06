# -*- coding: utf-8 -*-
"""
LeetCode 073. 矩阵置零

题目链接: https://leetcode.cn/problems/set-matrix-zeroes/

难度: 中等
标签: 数组, 哈希表, 矩阵

题目描述:
给定一个 m x n 的矩阵，如果一个元素为 0 ，则将其所在行和列的所有元素都设为 0 。请使用 原地 算法。

示例 1:
输入: matrix = [[1,1,1],[1,0,1],[1,1,1]]
输出: [[1,0,1],[0,0,0],[1,0,1]]

示例 2:
输入: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
输出: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]

提示:
- m == matrix.length
- n == matrix[0].length
- 1 <= m, n <= 200
- -2^31 <= matrix[i][j] <= 2^31 - 1

核心思想:
使用第一行和第一列作为标记，记录哪些行和列需要置零。
时间复杂度: O(m * n)
空间复杂度: O(1)
"""


class Solution:
    def setZeroes(self, matrix):
        """
        使用第一行第一列作为标记
        """
        m, n = len(matrix), len(matrix[0])
        first_row_zero = any(matrix[0][j] == 0 for j in range(n))
        first_col_zero = any(matrix[i][0] == 0 for i in range(m))
        
        # 使用第一行和第一列记录需要置零的行和列
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
        
        # 根据标记置零
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0
        
        # 处理第一行和第一列
        if first_row_zero:
            for j in range(n):
                matrix[0][j] = 0
        
        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    matrix1 = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    print(f"输入: {matrix1}")
    solution.setZeroes(matrix1)
    print(f"输出: {matrix1}")  # [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
    
    # 测试用例 2
    matrix2 = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    print(f"\n输入: {matrix2}")
    solution.setZeroes(matrix2)
    print(f"输出: {matrix2}")  # [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
