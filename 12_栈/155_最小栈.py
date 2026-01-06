# -*- coding: utf-8 -*-
"""
LeetCode 155. 最小栈

题目链接: https://leetcode.cn/problems/min-stack/

难度: 中等
标签: 栈, 设计

题目描述:
设计一个支持 push ，pop ，top 操作，并能在常数时间内检索到最小元素的栈。

实现 MinStack 类:
- MinStack() 初始化堆栈对象。
- void push(int val) 将元素val推入堆栈。
- void pop() 删除堆栈顶部的元素。
- int top() 获取堆栈顶部的元素。
- int getMin() 获取堆栈中的最小元素。

示例 1:
输入:
["MinStack","push","push","push","getMin","pop","top","getMin"]
[[],[-2],[0],[-3],[],[],[],[]]

输出:
[null,null,null,null,-3,null,0,-2]

解释:
MinStack minStack = new MinStack();
minStack.push(-2);
minStack.push(0);
minStack.push(-3);
minStack.getMin();   --> 返回 -3.
minStack.pop();
minStack.top();      --> 返回 0.
minStack.getMin();   --> 返回 -2.

提示:
- -2^31 <= val <= 2^31 - 1
- pop、top 和 getMin 操作总是在 非空栈 上调用
- 最多调用 3 * 10^4 次 push、pop、top 和 getMin

核心思想:
使用辅助栈存储最小值：每次push时，同时push当前最小值到辅助栈。
时间复杂度: O(1) 所有操作
空间复杂度: O(n)
"""


class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []  # 辅助栈存储最小值
    
    def push(self, val):
        self.stack.append(val)
        # 如果辅助栈为空或新值更小，则push新值，否则push当前最小值
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
        else:
            self.min_stack.append(self.min_stack[-1])
    
    def pop(self):
        self.stack.pop()
        self.min_stack.pop()
    
    def top(self):
        return self.stack[-1]
    
    def getMin(self):
        return self.min_stack[-1]


if __name__ == '__main__':
    minStack = MinStack()
    minStack.push(-2)
    minStack.push(0)
    minStack.push(-3)
    print(f"getMin: {minStack.getMin()}")  # -3
    minStack.pop()
    print(f"top: {minStack.top()}")  # 0
    print(f"getMin: {minStack.getMin()}")  # -2
