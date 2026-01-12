# 17_技巧 - 快速掌握

## 🎯 技巧核心思想
**一句话总结**：位运算、数学技巧、特殊算法，巧妙的解题方法

**使用场景**：
- 位运算：只出现一次、异或运算
- 数学技巧：多数元素、下一个排列
- 特殊算法：颜色分类、寻找重复数

---

## 📚 题目快速讲解

### 136. 只出现一次的数字 ⭐⭐⭐⭐⭐
**核心思路**：异或运算，相同数字异或为0

**记忆模板**：
```python
def singleNumber(nums):
    result = 0
    for num in nums:
        result ^= num
    return result
```

**关键点**：
- **异或性质**：
  - `a ^ a = 0`
  - `a ^ 0 = a`
  - `a ^ b ^ a = b`
- **所有数字异或**：相同数字异或为0，最后剩下只出现一次的数字
- **时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 169. 多数元素 ⭐⭐⭐⭐⭐
**核心思路**：摩尔投票法，候选者计数，相同+1，不同-1

**记忆模板**：
```python
def majorityElement(nums):
    candidate = None
    count = 0
    
    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
    
    return candidate
```

**关键点**：
- **摩尔投票法**：维护候选者和计数
- **规则**：
  - 计数为0时，更新候选者
  - 相同+1，不同-1
- **原理**：多数元素的数量 > n/2，最终候选者一定是多数元素

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 075. 颜色分类 ⭐⭐⭐⭐
**核心思路**：荷兰国旗问题，三指针，left指向0的右边界，right指向2的左边界

**记忆模板**：
```python
def sortColors(nums):
    left = 0  # 0的右边界
    right = len(nums) - 1  # 2的左边界
    i = 0
    
    while i <= right:
        if nums[i] == 0:
            nums[i], nums[left] = nums[left], nums[i]
            left += 1
            i += 1
        elif nums[i] == 2:
            nums[i], nums[right] = nums[right], nums[i]
            right -= 1
            # 注意：i不增加，因为交换来的可能是0或1
        else:  # nums[i] == 1
            i += 1
```

**关键点**：
- **三指针**：`left`（0的右边界），`right`（2的左边界），`i`（当前指针）
- **交换规则**：
  - 0：与left交换，left和i都+1
  - 2：与right交换，right-1，i不变
  - 1：i+1
- **注意**：交换2时i不变，因为交换来的可能是0或1

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 031. 下一个排列 ⭐⭐⭐⭐
**核心思路**：从右往左找第一个降序，交换，反转

**记忆模板**：
```python
def nextPermutation(nums):
    n = len(nums)
    
    # 步骤1：从右往左找第一个降序位置
    i = n - 2
    while i >= 0 and nums[i] >= nums[i+1]:
        i -= 1
    
    if i >= 0:
        # 步骤2：从右往左找第一个大于nums[i]的数
        j = n - 1
        while j > i and nums[j] <= nums[i]:
            j -= 1
        # 交换
        nums[i], nums[j] = nums[j], nums[i]
    
    # 步骤3：反转i+1到末尾
    nums[i+1:] = reversed(nums[i+1:])
```

**关键点**：
- **找降序位置**：从右往左找第一个`nums[i] < nums[i+1]`
- **找交换位置**：从右往左找第一个`nums[j] > nums[i]`
- **交换**：交换i和j
- **反转**：反转i+1到末尾（使其最小）

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 287. 寻找重复数 ⭐⭐⭐⭐⭐
**核心思路**：快慢指针（类似环形链表），将数组看作链表

**记忆模板**：
```python
def findDuplicate(nums):
    # 步骤1：找相遇点（快慢指针）
    slow = fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    
    # 步骤2：找环入口（一个从头开始，一个从相遇点开始）
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    
    return slow
```

**关键点**：
- **将数组看作链表**：`nums[i]` 指向 `nums[nums[i]]`
- **找环**：重复数会形成环
- **快慢指针**：找相遇点
- **找入口**：一个从头开始，一个从相遇点开始，同速前进

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

## 🧠 快速记忆口诀

1. **只出现一次**：所有数字异或，相同为0
2. **多数元素**：摩尔投票，相同+1不同-1
3. **颜色分类**：三指针，left、right、i
4. **下一个排列**：找降序，交换，反转
5. **寻找重复数**：快慢指针，数组看作链表

---

## 💡 技巧常用方法

### 1. 位运算模板
```python
# 异或：a ^ a = 0, a ^ 0 = a
result = 0
for num in nums:
    result ^= num
```

### 2. 摩尔投票模板
```python
# 模板：摩尔投票
candidate = None
count = 0
for num in nums:
    if count == 0:
        candidate = num
    count += 1 if num == candidate else -1
```

### 3. 三指针模板
```python
# 模板：三指针
left = 0
right = len(nums) - 1
i = 0
while i <= right:
    if 条件1:
        # 处理left
    elif 条件2:
        # 处理right
    else:
        # 处理i
```

---

## 📝 刷题检查清单

- [ ] 只出现一次：能想到异或运算
- [ ] 多数元素：能想到摩尔投票法
- [ ] 颜色分类：能想到三指针
- [ ] 下一个排列：能想到找降序、交换、反转
- [ ] 寻找重复数：能想到快慢指针，数组看作链表

---

## 🎓 总结

**技巧 = 位运算 + 数学技巧 + 特殊算法**
- 位运算：异或、与、或
- 数学技巧：摩尔投票、下一个排列
- 特殊算法：三指针、快慢指针

**核心模式**：
1. 位运算（只出现一次）
2. 摩尔投票（多数元素）
3. 三指针（颜色分类）
4. 快慢指针（寻找重复数）
5. 数学技巧（下一个排列）
