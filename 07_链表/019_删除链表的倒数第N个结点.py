# -*- coding: utf-8 -*-
"""
LeetCode 019. 删除链表的倒数第N个结点

题目链接: https://leetcode.cn/problems/remove-nth-node-from-end-of-list/

难度: 中等
标签: 链表, 双指针

题目描述:
给你一个链表，删除链表的倒数第 n 个结点，并且返回链表的头结点。

示例 1:
输入: head = [1,2,3,4,5], n = 2
输出: [1,2,3,5]

示例 2:
输入: head = [1], n = 1
输出: []

示例 3:
输入: head = [1,2], n = 1
输出: [1]

提示:
- 链表中结点的数目为 sz
- 1 <= sz <= 30
- 0 <= Node.val <= 100
- 1 <= n <= sz

核心思想:
快慢指针：让快指针先走n步，然后快慢指针同时移动，当快指针到达末尾时，慢指针指向倒数第n+1个节点。
时间复杂度: O(L)，L是链表长度
空间复杂度: O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head, n):
        """
        快慢指针
        """
        dummy = ListNode(0)
        dummy.next = head
        
        fast = slow = dummy
        
        # 快指针先走n+1步
        for _ in range(n + 1):
            fast = fast.next
        
        # 快慢指针同时移动
        while fast:
            fast = fast.next
            slow = slow.next
        
        # 删除倒数第n个节点
        slow.next = slow.next.next
        
        return dummy.next


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建链表结构
    pass
