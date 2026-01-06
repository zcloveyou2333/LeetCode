# -*- coding: utf-8 -*-
"""
LeetCode 206. 反转链表

题目链接: https://leetcode.cn/problems/reverse-linked-list/

难度: 简单
标签: 递归, 链表

题目描述:
给你单链表的头节点 head ，请你反转链表，并返回反转后的链表。

示例 1:
输入: head = [1,2,3,4,5]
输出: [5,4,3,2,1]

示例 2:
输入: head = [1,2]
输出: [2,1]

示例 3:
输入: head = []
输出: []

提示:
- 链表中节点的数目范围是 [0, 5000]
- -5000 <= Node.val <= 5000

核心思想:
方法1: 迭代 - 使用三个指针prev, curr, next
方法2: 递归 - 递归反转后续节点，然后连接当前节点
时间复杂度: O(n)
空间复杂度: O(1) 迭代 / O(n) 递归
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head):
        """
        迭代解法
        """
        prev = None
        curr = head
        
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        
        return prev
    
    def reverseListRecursive(self, head):
        """
        递归解法
        """
        if not head or not head.next:
            return head
        
        new_head = self.reverseListRecursive(head.next)
        head.next.next = head
        head.next = None
        
        return new_head


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建链表结构
    pass
