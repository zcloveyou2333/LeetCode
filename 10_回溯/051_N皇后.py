# -*- coding: utf-8 -*-
"""
LeetCode 051. N皇后

题目链接: https://leetcode.cn/problems/n-queens/

难度: 困难
标签: 数组, 回溯

题目描述:
按照国际象棋的规则，皇后可以攻击与之处在同一行或同一列或同一斜线上的棋子。

n 皇后问题 研究的是如何将 n 个皇后放置在 n×n 的棋盘上，并且使皇后彼此之间不能相互攻击。

给你一个整数 n ，返回所有不同的 n 皇后问题 的解决方案。

每一种解法包含一个不同的 n 皇后问题 的棋子放置方案，该方案中 'Q' 和 '.' 分别代表了皇后和空位。

示例 1:
输入: n = 4
输出: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
解释: 如上图所示，4 皇后问题存在两个不同的解法。

示例 2:
输入: n = 1
输出: [["Q"]]

提示:
- 1 <= n <= 9

核心思想:
回溯：逐行放置皇后，使用三个集合记录已占用的列、主对角线、副对角线。
主对角线：row - col = 常数
副对角线：row + col = 常数
时间复杂度: O(n!)
空间复杂度: O(n)
"""


class Solution:
    def solveNQueens(self, n):
        """
        回溯算法
        """
        result = []
        # 使用集合记录已占用的列和两条对角线
        cols = set()
        diag1 = set()  # 主对角线：row - col
        diag2 = set()  # 副对角线：row + col
        
        def backtrack(row, path):
            # 终止条件：放置完所有行
            if row == n:
                result.append(path[:])
                return
            
            for col in range(n):
                # 检查是否可以放置
                if col in cols or (row - col) in diag1 or (row + col) in diag2:
                    continue
                
                # 选择
                cols.add(col)
                diag1.add(row - col)
                diag2.add(row + col)
                
                # 构建当前行的字符串
                row_str = '.' * col + 'Q' + '.' * (n - col - 1)
                path.append(row_str)
                
                # 递归
                backtrack(row + 1, path)
                
                # 撤销
                path.pop()
                cols.remove(col)
                diag1.remove(row - col)
                diag2.remove(row + col)
        
        backtrack(0, [])
        return result


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    n1 = 4
    print(f"输入: n = {n1}")
    result1 = solution.solveNQueens(n1)
    print(f"输出: {len(result1)} 种解法")
    for i, sol in enumerate(result1, 1):
        print(f"解法 {i}:")
        for row in sol:
            print(row)
    
    # 测试用例 2
    n2 = 1
    print(f"\n输入: n = {n2}")
    result2 = solution.solveNQueens(n2)
    print(f"输出: {result2}")
