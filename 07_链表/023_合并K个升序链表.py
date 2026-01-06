# -*- coding: utf-8 -*-
"""
LeetCode 023. 合并K个升序链表

题目链接: https://leetcode.cn/problems/merge-k-sorted-lists/

难度: 困难
标签: 链表, 分治, 堆（优先队列）, 归并排序

题目描述:
给你一个链表数组，每个链表都已经按升序排列。

请你将所有链表合并到一个升序链表中，返回合并后的链表。

示例 1:
输入: lists = [[1,4,5],[1,3,4],[2,6]]
输出: [1,1,2,3,4,4,5,6]
解释: 链表数组如下：
[
  1->4->5,
  1->3->4,
  2->6
]
将它们合并到一个有序链表中得到。
1->1->2->3->4->4->5->6

示例 2:
输入: lists = []
输出: []

示例 3:
输入: lists = [[]]
输出: []

提示:
- k == lists.length
- 0 <= k <= 10^4
- 0 <= lists[i].length <= 500
- -10^4 <= lists[i][j] <= 10^4
- lists[i] 按 升序 排列
- lists[i].length 的总和不超过 10^4

核心思想:
方法1: 分治合并 - 两两合并，类似归并排序
方法2: 优先队列 - 维护一个最小堆，每次取出最小的节点
时间复杂度: O(n log k)，n是总节点数，k是链表数
空间复杂度: O(1) 分治 / O(k) 优先队列
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists):
        """
        分治合并
        """
        if not lists:
            return None
        
        def merge_two(l1, l2):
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
        
        # 分治合并
        while len(lists) > 1:
            merged = []
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if i + 1 < len(lists) else None
                merged.append(merge_two(l1, l2))
            lists = merged
        
        return lists[0]
    
    def mergeKListsHeap(self, lists):
        """
        优先队列方法
        """
        import heapq
        
        if not lists:
            return None
        
        # 创建最小堆
        heap = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))
        
        dummy = ListNode(0)
        curr = dummy
        
        while heap:
            val, idx, node = heapq.heappop(heap)
            curr.next = node
            curr = curr.next
            
            if node.next:
                heapq.heappush(heap, (node.next.val, idx, node.next))
        
        return dummy.next


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建多个链表
    pass
