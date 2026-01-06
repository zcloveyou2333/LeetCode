# -*- coding: utf-8 -*-
"""
LeetCode 021. 合并两个有序链表

题目链接: https://leetcode.cn/problems/merge-two-sorted-lists/

难度: 简单
标签: 递归, 链表

题目描述:
将两个升序链表合并为一个新的 升序 链表并返回。新链表是通过拼接给定的两个链表的所有节点组成的。

示例 1:
输入: l1 = [1,2,4], l2 = [1,3,4]
输出: [1,1,2,3,4,4]

示例 2:
输入: l1 = [], l2 = []
输出: []

示例 3:
输入: l1 = [], l2 = [0]
输出: [0]

提示:
- 两个链表的节点数目范围是 [0, 50]
- -100 <= Node.val <= 100
- l1 和 l2 均按 非递减顺序 排列

核心思想:
双指针合并：比较两个链表的当前节点，将较小的节点连接到结果链表。
时间复杂度: O(m + n)
空间复杂度: O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1, list2):
        """
        迭代解法
        """
        dummy = ListNode(0)
        curr = dummy
        
        while list1 and list2:
            if list1.val <= list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        
        # 连接剩余部分
        curr.next = list1 if list1 else list2
        
        return dummy.next
    
    def mergeTwoListsRecursive(self, list1, list2):
        """
        递归解法
        """
        if not list1:
            return list2
        if not list2:
            return list1
        
        if list1.val <= list2.val:
            list1.next = self.mergeTwoListsRecursive(list1.next, list2)
            return list1
        else:
            list2.next = self.mergeTwoListsRecursive(list1, list2.next)
            return list2


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建链表结构
    pass
