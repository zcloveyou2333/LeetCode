# -*- coding: utf-8 -*-
"""
LeetCode 104. 二叉树的最大深度

题目链接: https://leetcode.cn/problems/maximum-depth-of-binary-tree/

难度: 简单
标签: 树, 深度优先搜索, 广度优先搜索, 二叉树

题目描述:
给定一个二叉树，找出其最大深度。

二叉树的深度为根节点到最远叶子节点的最长路径上的节点数。

说明: 叶子节点是指没有子节点的节点。

示例:
给定二叉树 [3,9,20,null,null,15,7]，

    3
   / \
  9  20
    /  \
   15   7

返回它的最大深度 3 。

核心思想:
递归：最大深度 = max(左子树深度, 右子树深度) + 1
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
    def maxDepth(self, root):
        """
        递归解法
        """
        if not root:
            return 0
        
        return max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1
    
    def maxDepthBFS(self, root):
        """
        BFS解法（层序遍历）
        """
        if not root:
            return 0
        
        from collections import deque
        queue = deque([root])
        depth = 0
        
        while queue:
            depth += 1
            size = len(queue)
            for _ in range(size):
                node = queue.popleft()
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        
        return depth


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树
    pass
