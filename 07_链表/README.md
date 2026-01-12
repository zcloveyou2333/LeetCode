# 07_链表 - 快速掌握

## 🎯 链表核心思想
**一句话总结**：虚拟头节点、快慢指针、递归，处理链表操作

**使用场景**：
- 基础操作：反转、合并、删除
- 快慢指针：找中点、判环、删除倒数第N个
- 递归：反转、合并、K个一组翻转
- 特殊结构：LRU缓存（双向链表+哈希）

---

## 📚 题目快速讲解

### 206. 反转链表 ⭐⭐⭐⭐⭐
**核心思路**：迭代（三指针）或递归

**记忆模板**：
```python
# 方法1：迭代（三指针）
prev = None
curr = head

while curr:
    next_node = curr.next  # 保存下一个节点
    curr.next = prev       # 反转
    prev = curr            # 前移
    curr = next_node       # 前移

return prev

# 方法2：递归
def reverseList(head):
    if not head or not head.next:
        return head
    
    new_head = reverseList(head.next)  # 反转后续节点
    head.next.next = head              # 连接当前节点
    head.next = None                   # 断开原连接
    return new_head
```

**关键点**：
- **迭代**：`prev, curr, next` 三指针
- **递归**：先反转后续，再连接当前
- 必须保存下一个节点，否则会丢失

**时间复杂度**：O(n) | **空间复杂度**：O(1) 迭代 / O(n) 递归

---

### 141. 环形链表 ⭐⭐⭐⭐
**核心思路**：快慢指针，相遇则有环

**记忆模板**：
```python
slow = fast = head

while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    
    if slow == fast:  # 相遇
        return True

return False
```

**关键点**：
- **快慢指针**：慢指针走1步，快指针走2步
- **相遇条件**：`slow == fast`
- **终止条件**：`fast` 或 `fast.next` 为None

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 142. 环形链表II ⭐⭐⭐⭐⭐
**核心思路**：快慢指针找环入口，相遇后一个从头开始

**记忆模板**：
```python
slow = fast = head

# 第一步：找相遇点
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow == fast:
        break
else:
    return None  # 无环

# 第二步：找环入口
ptr = head
while ptr != slow:
    ptr = ptr.next
    slow = slow.next

return ptr
```

**关键点**：
- **第一步**：快慢指针找相遇点
- **第二步**：一个从头开始，一个从相遇点开始，同速前进
- **数学原理**：相遇点到入口的距离 = 头到入口的距离

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 19. 删除链表的倒数第N个结点 ⭐⭐⭐⭐
**核心思路**：快慢指针，快指针先走N步

**记忆模板**：
```python
dummy = ListNode(0, head)  # 虚拟头节点
slow = fast = dummy

# 快指针先走N+1步
for _ in range(n + 1):
    fast = fast.next

# 快慢指针同时前进
while fast:
    slow = slow.next
    fast = fast.next

# 删除节点
slow.next = slow.next.next

return dummy.next
```

**关键点**：
- **虚拟头节点**：处理删除头节点的情况
- **快指针先走N+1步**：让慢指针指向要删除节点的前一个
- **删除**：`slow.next = slow.next.next`

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 21. 合并两个有序链表 ⭐⭐⭐⭐
**核心思路**：双指针合并，比较大小

**记忆模板**：
```python
dummy = ListNode(0)
curr = dummy

while list1 and list2:
    if list1.val < list2.val:
        curr.next = list1
        list1 = list1.next
    else:
        curr.next = list2
        list2 = list2.next
    curr = curr.next

# 连接剩余部分
curr.next = list1 if list1 else list2

return dummy.next
```

**关键点**：
- **虚拟头节点**：简化代码
- **比较大小**：谁小连谁
- **连接剩余**：最后连接剩余部分

**时间复杂度**：O(n+m) | **空间复杂度**：O(1)

---

### 25. K个一组翻转链表 ⭐⭐⭐⭐⭐
**核心思路**：递归 + 反转，先找K个节点，翻转，递归处理后续

**记忆模板**：
```python
def reverseKGroup(head, k):
    # 检查是否有K个节点
    curr = head
    count = 0
    while curr and count < k:
        curr = curr.next
        count += 1
    
    if count == k:
        # 反转前K个节点
        curr = reverseKGroup(curr, k)  # 递归处理后续
        
        # 反转当前K个节点
        while count > 0:
            next_node = head.next
            head.next = curr
            curr = head
            head = next_node
            count -= 1
        
        head = curr
    
    return head
```

**关键点**：
- **先检查**：是否有K个节点
- **递归**：先处理后续K个一组
- **反转**：反转当前K个节点
- **连接**：连接反转后的部分

**时间复杂度**：O(n) | **空间复杂度**：O(n/k) 递归栈

---

### 146. LRU缓存 ⭐⭐⭐⭐⭐
**核心思路**：双向链表 + 哈希表，双向链表维护顺序，哈希表O(1)查找

**记忆模板**：
```python
class DLinkedNode:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}  # 哈希表：key -> node
        # 双向链表：head <-> node1 <-> node2 <-> tail
        self.head = DLinkedNode()
        self.tail = DLinkedNode()
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _add_node(self, node):
        # 添加到头部
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
    
    def _remove_node(self, node):
        # 移除节点
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def _move_to_head(self, node):
        # 移到头部
        self._remove_node(node)
        self._add_node(node)
    
    def _pop_tail(self):
        # 移除尾部
        last = self.tail.prev
        self._remove_node(last)
        return last
    
    def get(self, key):
        if key in self.cache:
            node = self.cache[key]
            self._move_to_head(node)  # 移到头部
            return node.value
        return -1
    
    def put(self, key, value):
        if key in self.cache:
            # 更新
            node = self.cache[key]
            node.value = value
            self._move_to_head(node)
        else:
            # 新增
            if len(self.cache) >= self.capacity:
                # 删除尾部
                last = self._pop_tail()
                del self.cache[last.key]
            
            node = DLinkedNode(key, value)
            self.cache[key] = node
            self._add_node(node)
```

**关键点**：
- **双向链表**：维护访问顺序（最近使用的在头部）
- **哈希表**：O(1)查找
- **操作**：
  - `get`：移到头部
  - `put`：新增移到头部，满了删除尾部
- **辅助方法**：`_add_node`, `_remove_node`, `_move_to_head`, `_pop_tail`

**时间复杂度**：O(1) | **空间复杂度**：O(capacity)

---

## 🧠 快速记忆口诀

1. **反转链表**：三指针迭代，或递归反转后续
2. **环形链表**：快慢指针，相遇则有环
3. **环形链表II**：相遇后一个从头开始
4. **删除倒数N**：快指针先走N+1步
5. **合并链表**：双指针比较大小
6. **K个一组翻转**：递归+反转，先检查再翻转
7. **LRU缓存**：双向链表+哈希表，最近使用的在头部

---

## 💡 链表常用技巧

### 1. 虚拟头节点模板
```python
# 模板：简化边界处理
dummy = ListNode(0, head)
curr = dummy
# 处理逻辑
return dummy.next
```

### 2. 快慢指针模板
```python
# 模板：找中点、判环、删除倒数N
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
```

### 3. 反转链表模板
```python
# 模板：三指针迭代
prev = None
curr = head
while curr:
    next_node = curr.next
    curr.next = prev
    prev = curr
    curr = next_node
```

### 4. 双向链表模板
```python
# 模板：LRU缓存
class DLinkedNode:
    def __init__(self):
        self.prev = None
        self.next = None

# 添加、删除、移动节点
```

---

## 📝 其他题目快速参考

- **160. 相交链表**：双指针，A+B和B+A长度相同
- **234. 回文链表**：快慢指针找中点 + 反转后半部分
- **002. 两数相加**：模拟加法，注意进位
- **024. 两两交换节点**：递归或迭代，交换相邻节点
- **138. 随机链表复制**：哈希表或原地复制
- **148. 排序链表**：归并排序，快慢指针找中点
- **023. 合并K个链表**：分治或优先队列

---

## 📝 刷题检查清单

- [ ] 反转链表：能快速写出迭代和递归两种方法
- [ ] 环形链表：能想到快慢指针
- [ ] 环形链表II：能想到相遇后一个从头开始
- [ ] 删除倒数N：能想到快指针先走N+1步
- [ ] 合并链表：能想到双指针比较
- [ ] K个一组翻转：能想到递归+反转
- [ ] LRU缓存：能想到双向链表+哈希表

---

## 🎓 总结

**链表 = 虚拟头节点 + 快慢指针 + 递归**
- 虚拟头节点：简化边界处理
- 快慢指针：找中点、判环、删除倒数N
- 递归：反转、合并、K个一组翻转
- 特殊结构：双向链表（LRU缓存）

**核心模式**：
1. 虚拟头节点（删除、合并）
2. 快慢指针（找中点、判环）
3. 三指针反转（反转链表）
4. 递归处理（K个一组翻转）
5. 双向链表+哈希（LRU缓存）
