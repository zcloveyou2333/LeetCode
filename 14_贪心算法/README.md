# 14_贪心算法 - 快速掌握

## 🎯 贪心算法核心思想
**一句话总结**：局部最优 → 全局最优，每一步都做当前最优选择

**使用场景**：
- 股票问题：买卖股票最佳时机
- 跳跃问题：跳跃游戏
- 区间问题：划分字母区间

---

## 📚 题目快速讲解

### 121. 买卖股票的最佳时机 ⭐⭐⭐⭐
**核心思路**：贪心，遍历时记录最低价，计算最大利润

**记忆模板**：
```python
def maxProfit(prices):
    min_price = float('inf')
    max_profit = 0
    
    for price in prices:
        min_price = min(min_price, price)  # 更新最低价
        max_profit = max(max_profit, price - min_price)  # 计算最大利润
    
    return max_profit
```

**关键点**：
- **记录最低价**：遍历时记录历史最低价
- **计算利润**：当前价格 - 最低价
- **更新最大利润**：每次计算后更新

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 055. 跳跃游戏 ⭐⭐⭐⭐
**核心思路**：贪心，维护最远距离，判断能否到达

**记忆模板**：
```python
def canJump(nums):
    max_pos = 0  # 能到达的最远位置
    
    for i in range(len(nums)):
        if i > max_pos:  # 当前位置无法到达
            return False
        
        max_pos = max(max_pos, i + nums[i])  # 更新最远距离
        
        if max_pos >= len(nums) - 1:  # 能到达终点
            return True
    
    return True
```

**关键点**：
- **维护最远距离**：`max_pos = max(max_pos, i + nums[i])`
- **判断能否到达**：`i > max_pos` 时无法到达
- **提前返回**：能到达终点时提前返回

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 045. 跳跃游戏II ⭐⭐⭐⭐⭐
**核心思路**：贪心，记录步数，维护当前能到达的最远距离和下一步能到达的最远距离

**记忆模板**：
```python
def jump(nums):
    steps = 0
    end = 0  # 当前能到达的最远距离
    max_pos = 0  # 下一步能到达的最远距离
    
    for i in range(len(nums) - 1):  # 注意：不需要到最后一个
        max_pos = max(max_pos, i + nums[i])  # 更新下一步最远距离
        
        if i == end:  # 到达当前最远距离，需要跳一步
            steps += 1
            end = max_pos  # 更新当前最远距离
    
    return steps
```

**关键点**：
- **两个变量**：`end`（当前最远），`max_pos`（下一步最远）
- **步数增加**：到达`end`时，步数+1，更新`end`
- **注意**：循环到`len(nums) - 1`，不需要到最后一个

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 763. 划分字母区间 ⭐⭐⭐⭐
**核心思路**：贪心，记录每个字母最后出现位置，维护当前区间最远位置

**记忆模板**：
```python
def partitionLabels(s):
    last = {char: i for i, char in enumerate(s)}  # 记录最后出现位置
    
    result = []
    start = 0
    end = 0
    
    for i, char in enumerate(s):
        end = max(end, last[char])  # 更新当前区间最远位置
        
        if i == end:  # 到达区间末尾
            result.append(end - start + 1)
            start = i + 1
    
    return result
```

**关键点**：
- **记录最后位置**：用字典记录每个字母最后出现位置
- **维护区间**：`end = max(end, last[char])`
- **划分区间**：`i == end` 时划分一个区间

**时间复杂度**：O(n) | **空间复杂度**：O(1) 字符集大小固定

---

## 🧠 快速记忆口诀

1. **买卖股票**：记录最低价，计算最大利润
2. **跳跃游戏**：维护最远距离，判断能否到达
3. **跳跃游戏II**：记录步数，维护当前和下一步最远距离
4. **划分字母区间**：记录最后位置，维护区间最远位置

---

## 💡 贪心算法常用技巧

### 1. 贪心模板
```python
# 模板：局部最优 → 全局最优
result = 0
for item in items:
    if 贪心选择条件:
        result += 贪心选择
        # 更新状态
```

### 2. 维护最值模板
```python
# 模板：维护最值
max_val = 0
for item in items:
    max_val = max(max_val, 计算值)
```

### 3. 区间问题模板
```python
# 模板：区间问题
start = 0
end = 0
for i in range(n):
    end = max(end, 最远位置)
    if i == end:
        # 处理区间
        start = i + 1
```

---

## 📝 刷题检查清单

- [ ] 买卖股票：能想到记录最低价，计算利润
- [ ] 跳跃游戏：能想到维护最远距离
- [ ] 跳跃游戏II：能想到记录步数，维护两个最远距离
- [ ] 划分字母区间：能想到记录最后位置，维护区间

---

## 🎓 总结

**贪心算法 = 局部最优 → 全局最优**
- 股票问题：记录最低价
- 跳跃问题：维护最远距离
- 区间问题：维护区间最远位置

**核心模式**：
1. 记录最值（买卖股票）
2. 维护最远距离（跳跃游戏）
3. 区间划分（划分字母区间）
