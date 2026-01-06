# -*- coding: utf-8 -*-
"""
LeetCode 048. 旋转图像

题目链接: https://leetcode.cn/problems/rotate-image/

难度: 中等
标签: 数组, 数学, 矩阵

题目描述:
给定一个 n × n 的二维矩阵 matrix 表示一个图像。请你将图像顺时针旋转 90 度。

你必须在 原地 旋转图像，这意味着你需要直接修改输入的二维矩阵。请不要 使用另一个矩阵来旋转图像。

示例 1:
输入: matrix = [[1,2,3],[4,5,6],[7,8,9]]
输出: [[7,4,1],[8,5,2],[9,6,3]]

示例 2:
输入: matrix = [[5,1,9,11],[2,4,8,10],[13,3,6,7],[15,14,12,16]]
输出: [[15,13,2,5],[14,3,4,1],[12,6,8,9],[16,7,10,11]]

提示:
- n == matrix.length == matrix[i].length
- 1 <= n <= 20
- -1000 <= matrix[i][j] <= 1000

核心思想:
方法1: 转置 + 水平翻转
方法2: 四角交换：matrix[i][j] → matrix[j][n-1-i] → matrix[n-1-i][n-1-j] → matrix[n-1-j][i] → matrix[i][j]
时间复杂度: O(n^2)
空间复杂度: O(1)
"""


class Solution:
    def rotate(self, matrix):
        """
        转置 + 水平翻转
        """
        n = len(matrix)
        
        # 转置
        for i in range(n):
            for j in range(i, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        # 水平翻转
        for i in range(n):
            matrix[i].reverse()
    
    def rotate2(self, matrix):
        """
        四角交换
        """
        n = len(matrix)
        for i in range(n // 2):
            for j in range(i, n - 1 - i):
                temp = matrix[i][j]
                matrix[i][j] = matrix[n - 1 - j][i]
                matrix[n - 1 - j][i] = matrix[n - 1 - i][n - 1 - j]
                matrix[n - 1 - i][n - 1 - j] = matrix[j][n - 1 - i]
                matrix[j][n - 1 - i] = temp


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    matrix1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print(f"输入: {matrix1}")
    solution.rotate(matrix1)
    print(f"输出: {matrix1}")  # [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    
    # 测试用例 2
    matrix2 = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    print(f"\n输入: {matrix2}")
    solution.rotate(matrix2)
    print(f"输出: {matrix2}")
