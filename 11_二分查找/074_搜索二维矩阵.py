# -*- coding: utf-8 -*-
"""
LeetCode 074. 搜索二维矩阵

题目链接: https://leetcode.cn/problems/search-a-2d-matrix/

难度: 中等
标签: 数组, 二分查找, 矩阵

题目描述:
给你一个满足下述两条属性的 m x n 整数矩阵：

- 每行中的整数从左到右按非严格递增顺序排列。
- 每行的第一个整数大于前一行的最后一个整数。

给你一个整数 target ，如果 target 在矩阵中，返回 true ；否则，返回 false 。

示例 1:
输入: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
输出: true

示例 2:
输入: matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 13
输出: false

提示:
- m == matrix.length
- n == matrix[i].length
- 1 <= m, n <= 100
- -10^4 <= matrix[i][j], target <= 10^4

核心思想:
将二维矩阵看作一维数组进行二分查找。
时间复杂度: O(log(m * n))
空间复杂度: O(1)
"""


class Solution:
    def searchMatrix(self, matrix, target):
        """
        二分查找（将二维矩阵看作一维数组）
        """
        if not matrix or not matrix[0]:
            return False
        
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m * n - 1
        
        while left <= right:
            mid = (left + right) // 2
            # 将一维索引转换为二维坐标
            row = mid // n
            col = mid % n
            
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return False


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    matrix1 = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    target1 = 3
    print(f"输入: matrix = {matrix1}, target = {target1}")
    result1 = solution.searchMatrix(matrix1, target1)
    print(f"输出: {result1}")  # True
    
    # 测试用例 2
    target2 = 13
    print(f"\n输入: matrix = {matrix1}, target = {target2}")
    result2 = solution.searchMatrix(matrix1, target2)
    print(f"输出: {result2}")  # False
