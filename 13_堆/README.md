# 13_堆 - 快速掌握

## 🎯 堆核心思想
**一句话总结**：优先队列、大顶堆、小顶堆，维护最值

**使用场景**：
- Top K问题：第K大元素、前K高频
- 中位数：数据流中位数
- 合并：合并K个有序链表

---

## 📚 题目快速讲解

### 215. 数组中的第K个最大元素 ⭐⭐⭐⭐⭐
**核心思路**：小顶堆，维护大小为K的小顶堆

**记忆模板**：
```python
import heapq

def findKthLargest(nums, k):
    heap = []
    
    for num in nums:
        if len(heap) < k:
            heapq.heappush(heap, num)
        elif num > heap[0]:
            heapq.heapreplace(heap, num)
    
    return heap[0]
```

**关键点**：
- **小顶堆**：堆顶是最小值
- **维护K个**：堆大小保持为K
- **替换策略**：新元素 > 堆顶时，替换堆顶
- **结果**：堆顶就是第K大元素

**时间复杂度**：O(n log k) | **空间复杂度**：O(k)

---

### 347. 前K个高频元素 ⭐⭐⭐⭐
**核心思路**：哈希统计频率，小顶堆维护K个

**记忆模板**：
```python
import heapq
from collections import Counter

def topKFrequent(nums, k):
    # 统计频率
    count = Counter(nums)
    
    # 小顶堆维护K个
    heap = []
    for num, freq in count.items():
        if len(heap) < k:
            heapq.heappush(heap, (freq, num))
        elif freq > heap[0][0]:
            heapq.heapreplace(heap, (freq, num))
    
    return [num for freq, num in heap]
```

**关键点**：
- **统计频率**：用Counter统计
- **小顶堆**：按频率维护K个
- **替换策略**：新频率 > 堆顶频率时替换
- **返回**：堆中所有元素

**时间复杂度**：O(n log k) | **空间复杂度**：O(n)

---

### 295. 数据流的中位数 ⭐⭐⭐⭐⭐
**核心思路**：大顶堆+小顶堆，大顶堆存较小一半，小顶堆存较大一半

**记忆模板**：
```python
import heapq

class MedianFinder:
    def __init__(self):
        self.max_heap = []  # 大顶堆存较小一半（负数实现）
        self.min_heap = []  # 小顶堆存较大一半
    
    def addNum(self, num):
        # 先加入大顶堆
        heapq.heappush(self.max_heap, -num)
        
        # 大顶堆最大值 <= 小顶堆最小值
        if self.max_heap and self.min_heap and -self.max_heap[0] > self.min_heap[0]:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        
        # 保持平衡：大顶堆大小 = 小顶堆大小 或 大顶堆大小 = 小顶堆大小 + 1
        if len(self.max_heap) > len(self.min_heap) + 1:
            heapq.heappush(self.min_heap, -heapq.heappop(self.max_heap))
        elif len(self.min_heap) > len(self.max_heap):
            heapq.heappush(self.max_heap, -heapq.heappop(self.min_heap))
    
    def findMedian(self):
        if len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        else:
            return (-self.max_heap[0] + self.min_heap[0]) / 2
```

**关键点**：
- **两个堆**：大顶堆存较小一半，小顶堆存较大一半
- **大顶堆实现**：用负数实现大顶堆（Python只有小顶堆）
- **保持平衡**：大顶堆大小 = 小顶堆大小 或 +1
- **中位数**：
  - 奇数：大顶堆堆顶
  - 偶数：两个堆顶的平均值

**时间复杂度**：O(log n) | **空间复杂度**：O(n)

---

## 🧠 快速记忆口诀

1. **第K大元素**：小顶堆维护K个，堆顶是第K大
2. **前K高频**：哈希统计+小顶堆维护K个
3. **中位数**：大顶堆+小顶堆，保持平衡

---

## 💡 堆常用技巧

### 1. 小顶堆模板
```python
# 模板：维护K个元素的小顶堆
import heapq
heap = []
for num in nums:
    if len(heap) < k:
        heapq.heappush(heap, num)
    elif num > heap[0]:
        heapq.heapreplace(heap, num)
```

### 2. 大顶堆实现
```python
# Python只有小顶堆，用负数实现大顶堆
max_heap = []
heapq.heappush(max_heap, -num)  # 入堆
max_val = -heapq.heappop(max_heap)  # 出堆
```

### 3. 双堆模板
```python
# 模板：大顶堆+小顶堆
max_heap = []  # 较小一半
min_heap = []  # 较大一半
# 保持平衡
```

---

## 📝 刷题检查清单

- [ ] 第K大元素：能想到小顶堆维护K个
- [ ] 前K高频：能想到哈希统计+小顶堆
- [ ] 中位数：能想到大顶堆+小顶堆，保持平衡

---

## 🎓 总结

**堆 = 优先队列 + Top K + 中位数**
- 小顶堆：维护K个最大值
- 大顶堆：用负数实现
- 双堆：维护中位数

**核心模式**：
1. 小顶堆维护K个（第K大、前K高频）
2. 双堆平衡（中位数）
