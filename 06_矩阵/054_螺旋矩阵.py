# -*- coding: utf-8 -*-
"""
LeetCode 054. 螺旋矩阵

题目链接: https://leetcode.cn/problems/spiral-matrix/

难度: 中等
标签: 数组, 矩阵, 模拟

题目描述:
给你一个 m 行 n 列的矩阵 matrix ，请按照 顺时针螺旋顺序 ，返回矩阵中的所有元素。

示例 1:
输入: matrix = [[1,2,3],[4,5,6],[7,8,9]]
输出: [1,2,3,6,9,8,7,4,5]

示例 2:
输入: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
输出: [1,2,3,4,8,12,11,10,9,5,6,7]

提示:
- m == matrix.length
- n == matrix[i].length
- 1 <= m, n <= 10
- -100 <= matrix[i][j] <= 100

核心思想:
模拟螺旋遍历：定义四个边界top, bottom, left, right，按照右→下→左→上的顺序遍历。
时间复杂度: O(m * n)
空间复杂度: O(1) 不考虑结果数组
"""


class Solution:
    def spiralOrder(self, matrix):
        """
        模拟螺旋遍历
        """
        if not matrix:
            return []
        
        result = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        
        while top <= bottom and left <= right:
            # 向右
            for j in range(left, right + 1):
                result.append(matrix[top][j])
            top += 1
            
            # 向下
            for i in range(top, bottom + 1):
                result.append(matrix[i][right])
            right -= 1
            
            # 向左（需要检查是否还有行）
            if top <= bottom:
                for j in range(right, left - 1, -1):
                    result.append(matrix[bottom][j])
                bottom -= 1
            
            # 向上（需要检查是否还有列）
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    result.append(matrix[i][left])
                left += 1
        
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    matrix1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print(f"输入: {matrix1}")
    result1 = solution.spiralOrder(matrix1)
    print(f"输出: {result1}")  # [1, 2, 3, 6, 9, 8, 7, 4, 5]
    
    # 测试用例 2
    matrix2 = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
    print(f"\n输入: {matrix2}")
    result2 = solution.spiralOrder(matrix2)
    print(f"输出: {result2}")  # [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
