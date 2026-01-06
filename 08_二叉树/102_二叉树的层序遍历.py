# -*- coding: utf-8 -*-
"""
LeetCode 102. 二叉树的层序遍历

题目链接: https://leetcode.cn/problems/binary-tree-level-order-traversal/

难度: 中等
标签: 树, 广度优先搜索, 二叉树

题目描述:
给你二叉树的根节点 root ，返回其节点值的 层序遍历 。 （即逐层地，从左到右访问所有节点）。

示例 1:
输入: root = [3,9,20,null,null,15,7]
输出: [[3],[9,20],[15,7]]

示例 2:
输入: root = [1]
输出: [[1]]

示例 3:
输入: root = []
输出: []

提示:
- 树中节点数目在范围 [0, 2000] 内
- -1000 <= Node.val <= 1000

核心思想:
BFS（广度优先搜索）：使用队列，每次处理一层的所有节点。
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
    def levelOrder(self, root):
        """
        BFS层序遍历
        """
        if not root:
            return []
        
        from collections import deque
        result = []
        queue = deque([root])
        
        while queue:
            level_size = len(queue)
            level = []
            
            for _ in range(level_size):
                node = queue.popleft()
                level.append(node.val)
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            
            result.append(level)
        
        return result


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树
    pass
