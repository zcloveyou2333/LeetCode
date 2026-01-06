# -*- coding: utf-8 -*-
"""
LeetCode 226. 翻转二叉树

题目链接: https://leetcode.cn/problems/invert-binary-tree/

难度: 简单
标签: 树, 深度优先搜索, 广度优先搜索, 二叉树

题目描述:
给你一棵二叉树的根节点 root ，翻转这棵二叉树，并返回其根节点。

示例 1:
输入: root = [4,2,7,1,3,6,9]
输出: [4,7,2,9,6,3,1]

示例 2:
输入: root = [2,1,3]
输出: [2,3,1]

示例 3:
输入: root = []
输出: []

提示:
- 树中节点数目范围在 [0, 100] 内
- -100 <= Node.val <= 100

核心思想:
递归：交换左右子树，然后递归翻转左右子树。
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
    def invertTree(self, root):
        """
        递归解法
        """
        if not root:
            return None
        
        # 交换左右子树
        root.left, root.right = root.right, root.left
        
        # 递归翻转左右子树
        self.invertTree(root.left)
        self.invertTree(root.right)
        
        return root


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树
    pass
