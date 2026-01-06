# -*- coding: utf-8 -*-
"""
LeetCode 543. 二叉树的直径

题目链接: https://leetcode.cn/problems/diameter-of-binary-tree/

难度: 简单
标签: 树, 深度优先搜索, 二叉树

题目描述:
给你一棵二叉树的根节点，返回该树的 直径 。

二叉树的 直径 是指树中任意两个节点之间最长路径的 长度 。这条路径可能经过也可能不经过根节点 root 。

两节点之间路径的 长度 由它们之间边数表示。

示例 1:
输入: root = [1,2,3,4,5]
输出: 3
解释: 3 ，取路径 [4,2,1,3] 或 [5,2,1,3] 的长度。

示例 2:
输入: root = [1,2]
输出: 1

提示:
- 树中节点数目在范围 [1, 10^4] 内
- -100 <= Node.val <= 100

核心思想:
后序遍历：对于每个节点，直径 = 左子树高度 + 右子树高度
在递归过程中，返回节点的高度，同时更新全局最大直径。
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
    def diameterOfBinaryTree(self, root):
        """
        后序遍历
        """
        self.max_diameter = 0
        
        def depth(node):
            if not node:
                return 0
            
            left_depth = depth(node.left)
            right_depth = depth(node.right)
            
            # 更新最大直径
            self.max_diameter = max(self.max_diameter, left_depth + right_depth)
            
            # 返回当前节点的高度
            return max(left_depth, right_depth) + 1
        
        depth(root)
        return self.max_diameter


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树
    pass
