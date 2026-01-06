# -*- coding: utf-8 -*-
"""
LeetCode 101. 对称二叉树

题目链接: https://leetcode.cn/problems/symmetric-tree/

难度: 简单
标签: 树, 深度优先搜索, 广度优先搜索, 二叉树

题目描述:
给你一个二叉树的根节点 root ， 检查它是否轴对称。

示例 1:
输入: root = [1,2,2,3,4,4,3]
输出: true

示例 2:
输入: root = [1,2,2,null,3,null,3]
输出: false

提示:
- 树中节点数目在范围 [1, 1000] 内
- -100 <= Node.val <= 100

核心思想:
递归：比较左右子树是否镜像对称，即左子树的左节点 == 右子树的右节点，左子树的右节点 == 右子树的左节点。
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
    def isSymmetric(self, root):
        """
        递归解法
        """
        if not root:
            return True
        
        def is_mirror(left, right):
            if not left and not right:
                return True
            if not left or not right:
                return False
            return (left.val == right.val and 
                    is_mirror(left.left, right.right) and 
                    is_mirror(left.right, right.left))
        
        return is_mirror(root.left, root.right)


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树
    pass
