# -*- coding: utf-8 -*-
"""
LeetCode 199. 二叉树的右视图

题目链接: https://leetcode.cn/problems/binary-tree-right-side-view/

难度: 中等
标签: 树, 深度优先搜索, 广度优先搜索, 二叉树

题目描述:
给定一个二叉树的 根节点 root，想象自己站在它的右侧，按照从顶部到底部的顺序，返回从右侧所能看到的节点值。

示例 1:
输入: root = [1,2,3,null,5,null,4]
输出: [1,3,4]

示例 2:
输入: root = [1,null,3]
输出: [1,3]

示例 3:
输入: root = []
输出: []

提示:
- 二叉树的节点个数的范围是 [0,100]
- -100 <= Node.val <= 100

核心思想:
BFS层序遍历：每层最后一个节点就是右视图看到的节点。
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
    def rightSideView(self, root):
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
            for i in range(level_size):
                node = queue.popleft()
                
                # 记录每层最后一个节点
                if i == level_size - 1:
                    result.append(node.val)
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        
        return result


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树
    pass
