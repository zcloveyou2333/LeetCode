# -*- coding: utf-8 -*-
"""
LeetCode 098. 验证二叉搜索树

题目链接: https://leetcode.cn/problems/validate-binary-search-tree/

难度: 中等
标签: 树, 深度优先搜索, 二叉搜索树, 二叉树

题目描述:
给你一个二叉树的根节点 root ，判断其是否是一个有效的二叉搜索树。

有效 二叉搜索树定义如下：
- 节点的左子树只包含 小于 当前节点的数。
- 节点的右子树只包含 大于 当前节点的数。
- 所有左子树和右子树自身必须也是二叉搜索树。

示例 1:
输入: root = [2,1,3]
输出: true

示例 2:
输入: root = [5,1,4,null,null,3,6]
输出: false
解释: 根节点的值是 5 ，但是右子节点的值是 4 。

提示:
- 树中节点数目范围在[1, 10^4] 内
- -2^31 <= Node.val <= 2^31 - 1

核心思想:
方法1: 中序遍历 - BST的中序遍历是递增序列
方法2: 递归验证 - 每个节点必须在(min, max)范围内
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
    def isValidBST(self, root):
        """
        中序遍历方法
        """
        stack = []
        prev = None
        curr = root
        
        while curr or stack:
            while curr:
                stack.append(curr)
                curr = curr.left
            
            curr = stack.pop()
            if prev is not None and curr.val <= prev:
                return False
            prev = curr.val
            curr = curr.right
        
        return True
    
    def isValidBSTRecursive(self, root):
        """
        递归验证方法
        """
        def validate(node, min_val, max_val):
            if not node:
                return True
            
            if node.val <= min_val or node.val >= max_val:
                return False
            
            return (validate(node.left, min_val, node.val) and 
                    validate(node.right, node.val, max_val))
        
        return validate(root, float('-inf'), float('inf'))


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树
    pass
