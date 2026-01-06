# -*- coding: utf-8 -*-
"""
LeetCode 105. 从前序与中序遍历序列构造二叉树

题目链接: https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

难度: 中等
标签: 树, 数组, 哈希表, 分治, 二叉树

题目描述:
给定两个整数数组 preorder 和 inorder ，其中 preorder 是二叉树的先序遍历， inorder 是同一棵树的中序遍历，请构造二叉树并返回其根节点。

示例 1:
输入: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
输出: [3,9,20,null,null,15,7]

示例 2:
输入: preorder = [-1], inorder = [-1]
输出: [-1]

提示:
- 1 <= preorder.length <= 3000
- inorder.length == preorder.length
- -3000 <= preorder[i], inorder[i] <= 3000
- preorder 和 inorder 均 无重复 元素
- inorder 均出现在 preorder
- preorder 保证 为二叉树的前序遍历序列
- inorder 保证 为二叉树的中序遍历序列

核心思想:
分治递归：
1. 前序遍历第一个元素是根节点
2. 在中序遍历中找到根节点，左边是左子树，右边是右子树
3. 递归构建左右子树
时间复杂度: O(n)
空间复杂度: O(n)
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder, inorder):
        """
        分治递归
        """
        if not preorder or not inorder:
            return None
        
        # 构建中序遍历的索引映射
        inorder_map = {val: idx for idx, val in enumerate(inorder)}
        
        def build(pre_start, pre_end, in_start, in_end):
            if pre_start > pre_end:
                return None
            
            # 前序遍历第一个元素是根节点
            root_val = preorder[pre_start]
            root = TreeNode(root_val)
            
            # 在中序遍历中找到根节点位置
            root_idx = inorder_map[root_val]
            left_size = root_idx - in_start
            
            # 递归构建左右子树
            root.left = build(pre_start + 1, pre_start + left_size, 
                            in_start, root_idx - 1)
            root.right = build(pre_start + left_size + 1, pre_end, 
                             root_idx + 1, in_end)
            
            return root
        
        return build(0, len(preorder) - 1, 0, len(inorder) - 1)


if __name__ == '__main__':
    solution = Solution()
    
    # 测试用例 1
    preorder1 = [3, 9, 20, 15, 7]
    inorder1 = [9, 3, 15, 20, 7]
    print(f"输入: preorder = {preorder1}, inorder = {inorder1}")
    result1 = solution.buildTree(preorder1, inorder1)
    print("输出: 构建的二叉树")
