# -*- coding: utf-8 -*-
"""
LeetCode 142. 环形链表II

题目链接: https://leetcode.cn/problems/linked-list-cycle-ii/

难度: 中等
标签: 哈希表, 链表, 双指针

题目描述:
给定一个链表的头节点  head ，返回链表开始入环的第一个节点。 如果链表无环，则返回 null。

如果链表中有某个节点，可以通过连续跟踪 next 指针再次到达，则链表中存在环。 为了表示给定链表中的环，评测系统内部使用整数 pos 来表示链表尾连接到链表中的位置（索引从 0 开始）。如果 pos 是 -1，则在该链表中没有环。注意：pos 不作为参数进行传递，仅仅是为了标识链表的实际情况。

不允许修改 链表。

示例 1:
输入: head = [3,2,0,-4], pos = 1
输出: 返回索引为 1 的链表节点
解释: 链表中有一个环，其尾部连接到第二个节点。

示例 2:
输入: head = [1,2], pos = 0
输出: 返回索引为 0 的链表节点
解释: 链表中有一个环，其尾部连接到第一个节点。

示例 3:
输入: head = [1], pos = -1
输出: 返回 null
解释: 链表中没有环。

提示:
- 链表中节点的数目范围在范围 [0, 10^4] 内
- -10^5 <= Node.val <= 10^5
- pos 的值为 -1 或者链表中的一个有效索引

核心思想:
快慢指针：先找到相遇点，然后一个指针从头开始，一个从相遇点开始，同时移动，相遇点就是环入口。
数学证明：设头到入口距离a，入口到相遇点距离b，相遇点到入口距离c，则：
2(a+b) = a+b+c+b → a = c
时间复杂度: O(n)
空间复杂度: O(1)
"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def detectCycle(self, head):
        """
        快慢指针找环入口
        """
        if not head or not head.next:
            return None
        
        slow = fast = head
        
        # 找到相遇点
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                break
        else:
            return None  # 无环
        
        # 一个从头开始，一个从相遇点开始
        ptr1 = head
        ptr2 = slow
        while ptr1 != ptr2:
            ptr1 = ptr1.next
            ptr2 = ptr2.next
        
        return ptr1


if __name__ == '__main__':
    solution = Solution()
    # 注意：实际测试需要构建带环的链表结构
    pass
