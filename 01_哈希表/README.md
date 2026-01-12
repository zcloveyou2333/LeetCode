# 01_哈希表 - 快速掌握

## 🎯 哈希表核心思想
**一句话总结**：用空间换时间，O(1) 查找，O(n) 空间

**使用场景**：
- 需要快速查找：`target - num` 是否存在
- 需要分组：相同特征的元素归为一组
- 需要去重：判断元素是否出现过

---

## 📚 题目快速讲解

### 001. 两数之和 ⭐⭐⭐
**核心思路**：边遍历边查表，找 `target - 当前数`

**记忆模板**：
```python
hashmap = {}
for i, num in enumerate(nums):
    if target - num in hashmap:  # 找到了！
        return [hashmap[target - num], i]
    hashmap[num] = i  # 先存起来，后面可能用到
```

**关键点**：
- 先查表，再存表（避免自己和自己匹配）
- 返回的是索引，所以存 `{值: 索引}`

**时间复杂度**：O(n) | **空间复杂度**：O(n)

---

### 049. 字母异位词分组 ⭐⭐⭐
**核心思路**：相同字母组成的词 → 排序后相同 → 用排序结果当 key

**记忆模板**：
```python
groups = defaultdict(list)
for s in strs:
    key = ''.join(sorted(s))  # 排序后作为key
    groups[key].append(s)
return list(groups.values())
```

**关键点**：
- 异位词 = 字母相同，顺序不同
- 排序后相同的词 → 同一组
- 用 `defaultdict(list)` 简化代码

**时间复杂度**：O(n*k*log k) | **空间复杂度**：O(n*k)

**替代方法**（字符计数）：
```python
count = [0] * 26
for char in s:
    count[ord(char) - ord('a')] += 1
key = tuple(count)  # 用计数数组当key
```

---

### 128. 最长连续序列 ⭐⭐⭐⭐
**核心思路**：只从连续序列的起点开始数，避免重复计算

**记忆模板**：
```python
num_set = set(nums)
max_length = 0

for num in num_set:
    if num - 1 not in num_set:  # 是起点！
        length = 1
        while num + 1 in num_set:  # 向后数
            num += 1
            length += 1
        max_length = max(max_length, length)
```

**关键点**：
- 先转 set，O(1) 查找
- **只从起点开始**：`num - 1` 不在 set 中 → 这是起点
- 从起点向后数，记录最长长度

**为什么只从起点开始？**
- 避免重复计算：如果从中间开始，会重复计算前面的部分
- 例如：[1,2,3,4] 如果从 2 开始，会得到 3；从 1 开始，得到 4

**时间复杂度**：O(n) | **空间复杂度**：O(n)

---

## 🧠 快速记忆口诀

1. **两数之和**：边遍历边查表，找补数
2. **字母分组**：排序当 key，相同归一组
3. **最长连续**：起点开始数，set 来加速

---

## 💡 哈希表常用技巧

### 1. 查找类（两数之和模式）
```python
# 模板：查找 target - num
hashmap = {}
for i, num in enumerate(nums):
    if target - num in hashmap:
        return [hashmap[target - num], i]
    hashmap[num] = i
```

### 2. 分组类（字母分组模式）
```python
# 模板：相同特征分组
groups = defaultdict(list)
for item in items:
    key = get_key(item)  # 提取特征
    groups[key].append(item)
return list(groups.values())
```

### 3. 去重/存在性检查
```python
# 模板：快速判断是否存在
num_set = set(nums)
if num in num_set:  # O(1) 查找
    # 处理逻辑
```

---

## 📝 刷题检查清单

- [ ] 两数之和：能快速写出边遍历边查表的代码
- [ ] 字母分组：能想到用排序或计数作为 key
- [ ] 最长连续：能想到只从起点开始，避免重复计算

---

## 🎓 总结

**哈希表 = 快速查找的字典**
- 查找：O(1) 时间复杂度
- 代价：O(n) 空间复杂度
- 适用：需要频繁查找、分组、去重的场景

**三个题目三种模式**：
1. 查找补数（两数之和）
2. 特征分组（字母异位词）
3. 起点遍历（最长连续序列）
