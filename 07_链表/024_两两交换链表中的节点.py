# -*- coding: utf-8 -*-
"""
LeetCode 024. 两两交换链表中的节点

题目链接: https://leetcode.cn/problems/swap-nodes-in-pairs/

难度: 中等
标签: 递归, 链表

题目描述:
给你一个链表，两两交换其中相邻的节点，并返回交换后链表的头节点。你必须在不修改节点内部的值的情况下完成本题（即，只能进行节点交换）。

示例 1:
输入: head = [1,2,3,4]
输出: [2,1,4,3]

示例 2:
输入: head = []
输出: []

示例 3:
输入: head = [1]
输出: [1]

提示:
- 链表中节点的数目在范围 [0, 100] 内
- 0 <= Node.val <= 100

核心思想:
方法1: 迭代 - 使用虚拟头节点，每次交换相邻两个节点
方法2: 递归 - 递归处理后续节点，然后交换前两个节点
时间复杂度: O(n)
空间复杂度: O(1) 迭代 / O(n) 递归
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def swapPairs(self, head):
        """
        迭代解法
        """
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        
        while prev.next and prev.next.next:
            # 要交换的两个节点
            node1 = prev.next
            node2 = prev.next.next
            
            # 交换
            prev.next = node2
            node1.next = node2.next
            node2.next = node1
            
            # 更新prev
            prev = node1
        
        return dummy.next
    
    def swapPairsRecursive(self, head):
        """
        递归解法
        """
        if not head or not head.next:
            return head
        
        # 保存第二个节点
        new_head = head.next
        # 递归处理后续节点
        head.next = self.swapPairsRecursive(new_head.next)
        # 交换前两个节点
        new_head.next = head
        
        return new_head


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建链表结构
    pass
