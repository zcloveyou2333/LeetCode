# -*- coding: utf-8 -*-
"""
LeetCode 230. 二叉搜索树中第K小的元素

题目链接: https://leetcode.cn/problems/kth-smallest-element-in-a-bst/

难度: 中等
标签: 树, 深度优先搜索, 二叉搜索树, 二叉树

题目描述:
给定一个二叉搜索树的根节点 root ，和一个整数 k ，请你设计一个算法查找其中第 k 个最小元素（从 1 开始计数）。

示例 1:
输入: root = [3,1,4,null,2], k = 1
输出: 1

示例 2:
输入: root = [5,3,6,2,4,null,null,1], k = 3
输出: 3

提示:
- 树中的节点数为 n
- 1 <= k <= n <= 10^4
- 0 <= Node.val <= 10^4

核心思想:
中序遍历：BST的中序遍历是递增序列，第k个访问的节点就是第k小的元素。
时间复杂度: O(H + k)，H是树的高度
空间复杂度: O(H)
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self, root, k):
        """
        中序遍历
        """
        stack = []
        curr = root
        count = 0
        
        while curr or stack:
            while curr:
                stack.append(curr)
                curr = curr.left
            
            curr = stack.pop()
            count += 1
            if count == k:
                return curr.val
            
            curr = curr.right
        
        return -1


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建BST
    pass
