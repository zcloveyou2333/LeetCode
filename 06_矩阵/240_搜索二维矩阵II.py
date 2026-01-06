# -*- coding: utf-8 -*-
"""
LeetCode 240. 搜索二维矩阵II

题目链接: https://leetcode.cn/problems/search-a-2d-matrix-ii/

难度: 中等
标签: 数组, 二分查找, 分治, 矩阵

题目描述:
编写一个高效的算法来搜索 m x n 矩阵 matrix 中的一个目标值 target 。该矩阵具有以下特性：

- 每行的元素从左到右升序排列。
- 每列的元素从上到下升序排列。

示例 1:
输入: matrix = [[1,4,7,11],[2,5,8,12],[3,6,9,16],[10,13,14,17]], target = 5
输出: true

示例 2:
输入: matrix = [[1,4,7,11],[2,5,8,12],[3,6,9,16],[10,13,14,17]], target = 3
输出: false

提示:
- m == matrix.length
- n == matrix[i].length
- 1 <= n, m <= 300
- -10^9 <= matrix[i][j] <= 10^9
- 每行的所有元素从左到右升序排列
- 每列的所有元素从上到下升序排列
- -10^9 <= target <= 10^9

核心思想:
从右上角开始搜索：
- 如果当前值 > target，向左移动（排除当前列）
- 如果当前值 < target，向下移动（排除当前行）
时间复杂度: O(m + n)
空间复杂度: O(1)
"""


class Solution:
    def searchMatrix(self, matrix, target):
        """
        从右上角开始搜索
        """
        if not matrix:
            return False
        
        m, n = len(matrix), len(matrix[0])
        row, col = 0, n - 1
        
        while row < m and col >= 0:
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                col -= 1  # 向左移动
            else:
                row += 1  # 向下移动
        
        return False


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    matrix1 = [[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]]
    target1 = 5
    print(f"输入: matrix = {matrix1}, target = {target1}")
    result1 = solution.searchMatrix(matrix1, target1)
    print(f"输出: {result1}")  # True
    
    # 测试用例 2
    target2 = 3
    print(f"\n输入: matrix = {matrix1}, target = {target2}")
    result2 = solution.searchMatrix(matrix1, target2)
    print(f"输出: {result2}")  # False
