# -*- coding: utf-8 -*-
"""
LeetCode 148. 排序链表

题目链接: https://leetcode.cn/problems/sort-list/

难度: 中等
标签: 链表, 双指针, 分治, 排序, 归并排序

题目描述:
给你链表的头结点 head ，请将其按 升序 排列并返回 排序后的链表 。

示例 1:
输入: head = [4,2,1,3]
输出: [1,2,3,4]

示例 2:
输入: head = [-1,5,3,4,0]
输出: [-1,0,3,4,5]

示例 3:
输入: head = []
输出: []

提示:
- 链表中节点的数目在范围 [0, 5 * 10^4] 内
- -10^5 <= Node.val <= 10^5

核心思想:
归并排序：
1. 使用快慢指针找到中点，分割链表
2. 递归排序左右两部分
3. 合并两个有序链表
时间复杂度: O(n log n)
空间复杂度: O(log n) 递归栈
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def sortList(self, head):
        """
        归并排序
        """
        if not head or not head.next:
            return head
        
        # 找到中点
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        # 分割链表
        mid = slow.next
        slow.next = None
        
        # 递归排序
        left = self.sortList(head)
        right = self.sortList(mid)
        
        # 合并
        return self.merge(left, right)
    
    def merge(self, l1, l2):
        """
        合并两个有序链表
        """
        dummy = ListNode(0)
        curr = dummy
        
        while l1 and l2:
            if l1.val <= l2.val:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next
        
        curr.next = l1 if l1 else l2
        
        return dummy.next


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建链表结构
    pass
