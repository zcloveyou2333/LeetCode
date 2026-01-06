# -*- coding: utf-8 -*-
"""
LeetCode 236. 二叉树的最近公共祖先

题目链接: https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree/

难度: 中等
标签: 树, 深度优先搜索, 二叉树

题目描述:
给定一个二叉树, 找到该树中两个指定节点的最近公共祖先。

百度百科中最近公共祖先的定义为："对于有根树 T 的两个节点 p、q，最近公共祖先表示为一个节点 x，满足 x 是 p、q 的祖先且 x 的深度尽可能大（一个节点也可以是它自己的祖先）。"

示例 1:
输入: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 1
输出: 3
解释: 节点 5 和节点 1 的最近公共祖先是节点 3。

示例 2:
输入: root = [3,5,1,6,2,0,8,null,null,7,4], p = 5, q = 4
输出: 5
解释: 节点 5 和节点 4 的最近公共祖先是节点 5。因为根据定义最近公共祖先节点可以为节点本身。

示例 3:
输入: root = [1,2], p = 1, q = 2
输出: 1

提示:
- 树中节点数目在范围 [2, 10^5] 内。
- -10^9 <= Node.val <= 10^9
- 所有 Node.val 互不相同 。
- p != q
- p 和 q 均存在于给定的二叉树中。

核心思想:
递归：如果当前节点是p或q，返回当前节点；否则递归查找左右子树。
如果左右子树都有返回值，说明当前节点是LCA；如果只有一边有返回值，返回那一边的结果。
时间复杂度: O(n)
空间复杂度: O(h)，h是树的高度
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution:
    def lowestCommonAncestor(self, root, p, q):
        """
        递归解法
        """
        if not root or root == p or root == q:
            return root
        
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        
        # 如果左右子树都有返回值，说明当前节点是LCA
        if left and right:
            return root
        
        # 如果只有一边有返回值，返回那一边的结果
        return left if left else right


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树和指定p、q节点
    pass
