# 04_子串子数组 - 快速掌握

## 🎯 子串子数组核心思想
**一句话总结**：前缀和、单调队列、滑动窗口进阶，解决子串/子数组问题

**使用场景**：
- 前缀和：快速计算子数组和
- 单调队列：维护窗口最值
- 滑动窗口进阶：最小覆盖子串

---

## 📚 题目快速讲解

### 560. 和为K的子数组 ⭐⭐⭐⭐
**核心思路**：前缀和 + 哈希表，找 `prefixSum[j] - prefixSum[i] = k`

**记忆模板**：
```python
prefix_sum = {0: 1}  # 前缀和为0出现1次（空数组）
current_sum = 0
count = 0

for num in nums:
    current_sum += num
    
    # 找 prefixSum[j] - prefixSum[i] = k
    # 即 current_sum - target 是否出现过
    if current_sum - k in prefix_sum:
        count += prefix_sum[current_sum - k]
    
    # 记录当前前缀和
    prefix_sum[current_sum] = prefix_sum.get(current_sum, 0) + 1

return count
```

**关键点**：
- **前缀和思想**：`prefixSum[j] - prefixSum[i] = k` → `prefixSum[i] = prefixSum[j] - k`
- 用哈希表记录前缀和出现的次数
- **初始化**：`{0: 1}` 表示空数组的前缀和为0
- 边遍历边查找，边记录

**时间复杂度**：O(n) | **空间复杂度**：O(n)

---

### 239. 滑动窗口最大值 ⭐⭐⭐⭐⭐
**核心思路**：单调递减队列，队头是最大值

**记忆模板**：
```python
from collections import deque

def maxSlidingWindow(nums, k):
    dq = deque()  # 存储索引，值单调递减
    result = []
    
    for i in range(len(nums)):
        # 移除窗口外的元素
        while dq and dq[0] <= i - k:
            dq.popleft()
        
        # 维护单调递减：移除小于当前值的元素
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()
        
        dq.append(i)
        
        # 窗口大小达到k时，记录结果
        if i >= k - 1:
            result.append(nums[dq[0]])  # 队头是最大值
    
    return result
```

**关键点**：
- **单调递减队列**：队头是最大值，队尾是最小值
- 存储索引而不是值，方便判断窗口范围
- **维护队列**：
  - 移除窗口外的元素（`dq[0] <= i - k`）
  - 移除小于当前值的元素（保持递减）
- 窗口大小达到k时，队头就是最大值

**时间复杂度**：O(n) | **空间复杂度**：O(k)

---

### 076. 最小覆盖子串 ⭐⭐⭐⭐⭐
**核心思路**：滑动窗口，用need map记录需要字符，valid计数

**记忆模板**：
```python
from collections import defaultdict

need = defaultdict(int)
window = defaultdict(int)

for char in t:
    need[char] += 1

left = 0
valid = 0  # 记录窗口中满足need条件的字符个数
start = 0
min_len = float('inf')

for right in range(len(s)):
    # 扩展右边界
    char = s[right]
    if char in need:
        window[char] += 1
        if window[char] == need[char]:  # 字符数量满足要求
            valid += 1
    
    # 收缩左边界：窗口满足条件时
    while valid == len(need):
        # 更新最小窗口
        if right - left + 1 < min_len:
            min_len = right - left + 1
            start = left
        
        # 移除左边字符
        char_left = s[left]
        if char_left in need:
            if window[char_left] == need[char_left]:
                valid -= 1
            window[char_left] -= 1
        left += 1

return "" if min_len == float('inf') else s[start:start+min_len]
```

**关键点**：
- **need map**：记录需要哪些字符，每个需要几个
- **window map**：记录窗口中字符的数量
- **valid计数**：记录窗口中满足need条件的字符个数
- **收缩条件**：`valid == len(need)` 时窗口满足条件
- 收缩时更新最小窗口

**时间复杂度**：O(n) | **空间复杂度**：O(m)，m是字符集大小

---

## 🧠 快速记忆口诀

1. **和为K子数组**：前缀和+哈希，找差值等于K
2. **滑动窗口最大值**：单调递减队列，队头是最大值
3. **最小覆盖子串**：滑动窗口，need map + valid计数

---

## 💡 子串子数组常用技巧

### 1. 前缀和模板
```python
# 模板：前缀和 + 哈希表
prefix_sum = {0: 1}
current_sum = 0

for num in nums:
    current_sum += num
    # 查找 current_sum - target
    if current_sum - target in prefix_sum:
        # 处理逻辑
    prefix_sum[current_sum] = prefix_sum.get(current_sum, 0) + 1
```

### 2. 单调队列模板
```python
# 模板：单调递减队列（求最大值）
dq = deque()
for i in range(len(nums)):
    # 移除窗口外的元素
    while dq and dq[0] <= i - k:
        dq.popleft()
    
    # 维护单调性
    while dq and nums[dq[-1]] < nums[i]:
        dq.pop()
    
    dq.append(i)
    # 队头是最大值
```

### 3. 滑动窗口进阶模板
```python
# 模板：need map + valid计数
need = defaultdict(int)
window = defaultdict(int)
valid = 0

for right in range(len(s)):
    # 扩展右边界
    # 更新valid
    
    while valid == len(need):  # 满足条件
        # 更新结果
        # 收缩左边界
```

---

## 📝 刷题检查清单

- [ ] 和为K子数组：能想到前缀和+哈希，找差值
- [ ] 滑动窗口最大值：能想到单调递减队列
- [ ] 最小覆盖子串：能想到need map + valid计数

---

## 🎓 总结

**子串子数组 = 前缀和 + 单调队列 + 滑动窗口进阶**
- 前缀和：快速计算子数组和
- 单调队列：维护窗口最值
- 滑动窗口进阶：复杂条件判断

**三种模式**：
1. 前缀和+哈希（和为K）
2. 单调队列（窗口最值）
3. 滑动窗口+need map（最小覆盖）
