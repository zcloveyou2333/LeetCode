# -*- coding: utf-8 -*-
"""
LeetCode 234. 回文链表

题目链接: https://leetcode.cn/problems/palindrome-linked-list/

难度: 简单
标签: 栈, 递归, 链表, 双指针

题目描述:
给你一个单链表的头节点 head ，请你判断该链表是否为回文链表。如果是，返回 true ；否则，返回 false 。

示例 1:
输入: head = [1,2,2,1]
输出: true

示例 2:
输入: head = [1,2]
输出: false

提示:
- 链表中节点数目在范围[1, 10^5] 内
- 0 <= Node.val <= 9

核心思想:
1. 快慢指针找到中点
2. 反转后半部分链表
3. 比较前半部分和反转后的后半部分
时间复杂度: O(n)
空间复杂度: O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def isPalindrome(self, head):
        """
        快慢指针 + 反转链表
        """
        if not head or not head.next:
            return True
        
        # 快慢指针找中点
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        # 反转后半部分
        second_half = self.reverse(slow.next)
        first_half = head
        
        # 比较两部分
        while second_half:
            if first_half.val != second_half.val:
                return False
            first_half = first_half.next
            second_half = second_half.next
        
        return True
    
    def reverse(self, head):
        """
        反转链表
        """
        prev = None
        curr = head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        return prev


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建链表结构
    pass
