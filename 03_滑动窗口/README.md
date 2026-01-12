# 03_滑动窗口 - 快速掌握

## 🎯 滑动窗口核心思想
**一句话总结**：维护一个窗口，右扩左缩，找到满足条件的子串/子数组

**使用场景**：
- 子串问题：无重复字符、最小覆盖子串
- 子数组问题：固定大小窗口、最大/最小子数组
- 字符串匹配：字母异位词

---

## 📚 题目快速讲解

### 003. 无重复字符的最长子串 ⭐⭐⭐⭐⭐
**核心思路**：滑动窗口 + 哈希表，遇到重复字符时收缩左边界

**记忆模板**：
```python
char_map = {}  # 记录字符最后出现的位置
left = 0
max_length = 0

for right in range(len(s)):
    # 如果字符已存在且在当前窗口内，移动左边界
    if s[right] in char_map and char_map[s[right]] >= left:
        left = char_map[s[right]] + 1
    
    char_map[s[right]] = right  # 更新字符位置
    max_length = max(max_length, right - left + 1)

return max_length
```

**关键点**：
- 用哈希表记录字符**最后出现的位置**
- **收缩条件**：字符已存在 **且** 在当前窗口内（`>= left`）
- 移动左边界到重复字符的下一位
- 每次更新最大长度

**时间复杂度**：O(n) | **空间复杂度**：O(min(m, n))，m是字符集大小

**替代写法**（用set）：
```python
char_set = set()
left = 0
max_length = 0

for right in range(len(s)):
    while s[right] in char_set:  # 收缩左边界直到无重复
        char_set.remove(s[left])
        left += 1
    
    char_set.add(s[right])
    max_length = max(max_length, right - left + 1)
```

---

### 438. 找到字符串中所有字母异位词 ⭐⭐⭐⭐
**核心思路**：固定大小滑动窗口，比较字符计数数组

**记忆模板**：
```python
from collections import Counter

p_count = Counter(p)
window_count = Counter()
result = []
left = 0

for right in range(len(s)):
    # 右边界扩展
    window_count[s[right]] += 1
    
    # 窗口大小达到p的长度
    if right - left + 1 == len(p):
        # 判断是否是异位词
        if window_count == p_count:
            result.append(left)
        
        # 左边界收缩
        window_count[s[left]] -= 1
        if window_count[s[left]] == 0:
            del window_count[s[left]]
        left += 1

return result
```

**关键点**：
- **固定窗口大小**：窗口大小 = p的长度
- 用Counter比较字符计数
- 窗口右移时，移除最左边的字符，加入新字符
- 窗口大小达到p长度时，判断是否是异位词

**时间复杂度**：O(n) | **空间复杂度**：O(1) 字符集大小固定

**优化**（用数组代替Counter）：
```python
p_count = [0] * 26
window_count = [0] * 26

for char in p:
    p_count[ord(char) - ord('a')] += 1

left = 0
for right in range(len(s)):
    window_count[ord(s[right]) - ord('a')] += 1
    
    if right - left + 1 == len(p):
        if window_count == p_count:
            result.append(left)
        
        window_count[ord(s[left]) - ord('a')] -= 1
        left += 1
```

---

## 🧠 快速记忆口诀

1. **无重复子串**：滑动窗口，遇到重复收缩左边界
2. **字母异位词**：固定窗口，比较字符计数

---

## 💡 滑动窗口常用技巧

### 1. 动态窗口模板（无重复字符模式）
```python
# 模板：右扩左缩，维护窗口
left = 0
for right in range(len(s)):
    # 扩展右边界
    # 处理新加入的元素
    
    # 收缩左边界（while循环）
    while 不满足条件:
        # 移除左边元素
        left += 1
    
    # 更新结果
```

### 2. 固定窗口模板（字母异位词模式）
```python
# 模板：固定大小窗口
left = 0
for right in range(len(s)):
    # 扩展右边界
    
    # 窗口大小达到目标
    if right - left + 1 == 目标大小:
        # 处理逻辑
        # 收缩左边界
        left += 1
```

### 3. 窗口维护技巧
- **哈希表记录**：字符位置、字符计数
- **收缩条件**：不满足条件时收缩
- **更新时机**：每次右边界扩展后更新结果

---

## 📝 刷题检查清单

- [ ] 无重复子串：能快速写出滑动窗口代码，注意收缩条件
- [ ] 字母异位词：能想到固定窗口，比较字符计数

---

## 🎓 总结

**滑动窗口 = 维护一个窗口，右扩左缩**
- 动态窗口：根据条件收缩
- 固定窗口：窗口大小固定
- 核心：用哈希表/数组维护窗口状态

**两种模式**：
1. 动态窗口（无重复字符）
2. 固定窗口（字母异位词）
