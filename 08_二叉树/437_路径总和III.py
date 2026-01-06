# -*- coding: utf-8 -*-
"""
LeetCode 437. 路径总和III

题目链接: https://leetcode.cn/problems/path-sum-iii/

难度: 中等
标签: 树, 深度优先搜索, 二叉树

题目描述:
给定一个二叉树的根节点 root ，和一个整数 targetSum ，求该二叉树里节点值之和等于 targetSum 的 路径 的数目。

路径 不需要从根节点开始，也不需要在叶子节点结束，但是路径方向必须是向下的（只能从父节点到子节点）。

示例 1:
输入: root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8
输出: 3
解释: 和等于 8 的路径有 3 条，如图所示。

示例 2:
输入: root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
输出: 3

提示:
- 二叉树的节点个数的范围是 [0,1000]
- -10^9 <= Node.val <= 10^9
- -1000 <= targetSum <= 1000

核心思想:
前缀和 + 哈希表：类似数组的子数组和问题，使用前缀和记录从根到当前节点的路径和。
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
    def pathSum(self, root, targetSum):
        """
        前缀和 + 哈希表
        """
        from collections import defaultdict
        
        prefix_sum = defaultdict(int)
        prefix_sum[0] = 1  # 前缀和为0出现1次
        count = 0
        
        def dfs(node, curr_sum):
            nonlocal count
            if not node:
                return
            
            curr_sum += node.val
            # 查找是否存在前缀和使得 curr_sum - prefix = targetSum
            count += prefix_sum[curr_sum - targetSum]
            
            # 更新前缀和
            prefix_sum[curr_sum] += 1
            
            # 递归处理左右子树
            dfs(node.left, curr_sum)
            dfs(node.right, curr_sum)
            
            # 回溯：移除当前前缀和
            prefix_sum[curr_sum] -= 1
        
        dfs(root, 0)
        return count


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建二叉树
    pass
