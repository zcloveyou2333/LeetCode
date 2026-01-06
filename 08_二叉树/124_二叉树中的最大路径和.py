# -*- coding: utf-8 -*-
"""
LeetCode 124. 二叉树中的最大路径和

题目链接: https://leetcode.cn/problems/binary-tree-maximum-path-sum/

难度: 困难
标签: 树, 深度优先搜索, 动态规划, 二叉树

题目描述:
二叉树中的 路径 被定义为一条节点序列，序列中每对相邻节点之间都存在一条边。同一个节点在一条路径序列中 至多出现一次 。该路径 至少包含一个 节点，且不一定经过根节点。

路径和 是路径中各节点值的总和。

给你一个二叉树的根节点 root ，返回其 最大路径和 。

示例 1:
输入: root = [1,2,3]
输出: 6
解释: 最优路径是 2 -> 1 -> 3 ，路径和为 2 + 1 + 3 = 6

示例 2:
输入: root = [-10,9,20,null,null,15,7]
输出: 42
解释: 最优路径是 15 -> 20 -> 7 ，路径和为 15 + 20 + 7 = 42

提示:
- 树中节点数目范围是 [1, 3 * 10^4]
- -1000 <= Node.val <= 1000

核心思想:
后序遍历：对于每个节点，计算以该节点为根的最大路径和。
返回该节点能贡献给父节点的最大单边路径和（只能选择左或右一边）。
同时更新全局最大路径和（可以包含左右两边）。
时间复杂度: O(n)
空间复杂度: O(h)，h是树的高度
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root):
        """
        后序遍历
        """
        self.max_sum = float('-inf')
        
        def max_gain(node):
            if not node:
                return 0
            
            # 递归计算左右子树的最大贡献值
            left_gain = max(max_gain(node.left), 0)
            right_gain = max(max_gain(node.right), 0)
            
            # 当前节点的最大路径和（可以包含左右子树）
            current_path_sum = node.val + left_gain + right_gain
            
            # 更新全局最大路径和
            self.max_sum = max(self.max_sum, current_path_sum)
            
            # 返回该节点能贡献给父节点的最大单边路径和
            return node.val + max(left_gain, right_gain)
        
        max_gain(root)
        return self.max_sum


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树
    pass
