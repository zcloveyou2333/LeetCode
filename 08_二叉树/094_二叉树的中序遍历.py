# -*- coding: utf-8 -*-
"""
LeetCode 094. 二叉树的中序遍历

题目链接: https://leetcode.cn/problems/binary-tree-inorder-traversal/

难度: 简单
标签: 栈, 树, 深度优先搜索, 二叉树

题目描述:
给定一个二叉树的根节点 root ，返回 它的 中序 遍历 。

示例 1:
输入: root = [1,null,2,3]
输出: [1,3,2]

示例 2:
输入: root = []
输出: []

示例 3:
输入: root = [1]
输出: [1]

提示:
- 树中节点数目在范围 [0, 100] 内
- -100 <= Node.val <= 100

核心思想:
中序遍历：左 → 根 → 右
方法1: 递归
方法2: 迭代（使用栈）
方法3: 莫里斯遍历（O(1)空间）
时间复杂度: O(n)
空间复杂度: O(n) 递归栈/栈 / O(1) 莫里斯
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def inorderTraversal(self, root):
        """
        递归解法
        """
        result = []
        
        def inorder(node):
            if node:
                inorder(node.left)
                result.append(node.val)
                inorder(node.right)
        
        inorder(root)
        return result
    
    def inorderTraversalIterative(self, root):
        """
        迭代解法（栈）
        """
        result = []
        stack = []
        curr = root
        
        while curr or stack:
            # 一直向左走到底
            while curr:
                stack.append(curr)
                curr = curr.left
            
            # 访问节点
            curr = stack.pop()
            result.append(curr.val)
            
            # 转向右子树
            curr = curr.right
        
        return result


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树
    pass
