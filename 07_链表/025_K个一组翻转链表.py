# -*- coding: utf-8 -*-
"""
LeetCode 025. K个一组翻转链表

题目链接: https://leetcode.cn/problems/reverse-nodes-in-k-group/

难度: 困难
标签: 递归, 链表

题目描述:
给你链表的头节点 head ，每 k 个节点一组进行翻转，请你返回修改后的链表。

k 是一个正整数，它的值小于或等于链表的长度。如果节点总数不是 k 的整数倍，那么请将最后剩余的节点保持原有顺序。

你不能只是单纯的改变节点内部的值，而是需要实际进行节点交换。

示例 1:
输入: head = [1,2,3,4,5], k = 2
输出: [2,1,4,3,5]

示例 2:
输入: head = [1,2,3,4,5], k = 3
输出: [3,2,1,4,5]

提示:
- 链表中的节点数目为 n
- 1 <= k <= n <= 5000
- 0 <= Node.val <= 1000

核心思想:
1. 先检查是否有k个节点
2. 如果有，翻转这k个节点
3. 递归处理后续节点
时间复杂度: O(n)
空间复杂度: O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head, k):
        """
        递归 + 翻转
        """
        # 检查是否有k个节点
        curr = head
        count = 0
        while curr and count < k:
            curr = curr.next
            count += 1
        
        # 如果有k个节点，进行翻转
        if count == k:
            # 递归处理后续节点
            curr = self.reverseKGroup(curr, k)
            
            # 翻转当前k个节点
            while count > 0:
                next_node = head.next
                head.next = curr
                curr = head
                head = next_node
                count -= 1
            
            head = curr
        
        return head


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建链表结构
    pass
