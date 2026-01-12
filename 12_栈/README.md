# 12_栈 - 快速掌握

## 🎯 栈核心思想
**一句话总结**：后进先出，单调栈维护最值，栈的应用

**使用场景**：
- 括号匹配：有效括号
- 单调栈：每日温度、最大矩形
- 表达式计算：字符串解码

---

## 📚 题目快速讲解

### 020. 有效的括号 ⭐⭐⭐⭐⭐
**核心思路**：栈，遇到左括号入栈，右括号匹配出栈

**记忆模板**：
```python
def isValid(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:  # 右括号
            if not stack or stack.pop() != mapping[char]:
                return False
        else:  # 左括号
            stack.append(char)
    
    return len(stack) == 0
```

**关键点**：
- **左括号入栈**：遇到左括号就入栈
- **右括号匹配**：遇到右括号，检查栈顶是否匹配
- **空栈检查**：右括号时栈为空，返回False
- **最后检查**：栈为空才有效

**时间复杂度**：O(n) | **空间复杂度**：O(n)

---

### 155. 最小栈 ⭐⭐⭐⭐
**核心思路**：辅助栈存最小值

**记忆模板**：
```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []  # 辅助栈存最小值
    
    def push(self, val):
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
    
    def pop(self):
        if self.stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()
    
    def top(self):
        return self.stack[-1]
    
    def getMin(self):
        return self.min_stack[-1]
```

**关键点**：
- **两个栈**：一个存数据，一个存最小值
- **入栈**：如果新值 <= 当前最小值，也入最小栈
- **出栈**：如果出栈的值等于最小值，最小栈也出栈
- **注意**：用 `<=` 而不是 `<`，处理重复最小值

**时间复杂度**：O(1) | **空间复杂度**：O(n)

---

### 739. 每日温度 ⭐⭐⭐⭐⭐
**核心思路**：单调递减栈，栈中存索引

**记忆模板**：
```python
def dailyTemperatures(temperatures):
    stack = []  # 存索引
    result = [0] * len(temperatures)
    
    for i, temp in enumerate(temperatures):
        # 维护单调递减栈
        while stack and temperatures[stack[-1]] < temp:
            prev_idx = stack.pop()
            result[prev_idx] = i - prev_idx
        stack.append(i)
    
    return result
```

**关键点**：
- **单调递减栈**：栈中温度递减
- **存索引**：栈中存索引，方便计算距离
- **出栈条件**：当前温度 > 栈顶温度
- **计算距离**：`result[prev_idx] = i - prev_idx`

**时间复杂度**：O(n) | **空间复杂度**：O(n)

---

### 084. 柱状图中最大的矩形 ⭐⭐⭐⭐⭐
**核心思路**：单调递增栈，计算以每个高度为矩形高度的最大面积

**记忆模板**：
```python
def largestRectangleArea(heights):
    stack = []  # 存索引
    max_area = 0
    
    for i, h in enumerate(heights):
        # 维护单调递增栈
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    
    # 处理剩余栈
    while stack:
        height = heights[stack.pop()]
        width = len(heights) if not stack else len(heights) - stack[-1] - 1
        max_area = max(max_area, height * width)
    
    return max_area
```

**关键点**：
- **单调递增栈**：栈中高度递增
- **计算面积**：以出栈高度为矩形高度
- **宽度计算**：
  - 栈为空：`width = i`
  - 栈不空：`width = i - stack[-1] - 1`
- **处理剩余**：最后处理栈中剩余元素

**时间复杂度**：O(n) | **空间复杂度**：O(n)

---

### 394. 字符串解码 ⭐⭐⭐⭐
**核心思路**：栈+字符串处理，遇到数字、字母、括号分别处理

**记忆模板**：
```python
def decodeString(s):
    stack = []
    curr_str = ""
    curr_num = 0
    
    for char in s:
        if char.isdigit():
            curr_num = curr_num * 10 + int(char)
        elif char == '[':
            stack.append((curr_str, curr_num))
            curr_str = ""
            curr_num = 0
        elif char == ']':
            prev_str, num = stack.pop()
            curr_str = prev_str + curr_str * num
        else:
            curr_str += char
    
    return curr_str
```

**关键点**：
- **数字**：累积数字
- **左括号**：入栈（当前字符串，数字）
- **右括号**：出栈，重复字符串
- **字母**：累积到当前字符串

**时间复杂度**：O(n) | **空间复杂度**：O(n)

---

## 🧠 快速记忆口诀

1. **有效括号**：左括号入栈，右括号匹配出栈
2. **最小栈**：辅助栈存最小值
3. **每日温度**：单调递减栈，存索引
4. **最大矩形**：单调递增栈，计算面积
5. **字符串解码**：栈处理括号，数字重复字符串

---

## 💡 栈常用技巧

### 1. 括号匹配模板
```python
# 模板：左括号入栈，右括号匹配
stack = []
for char in s:
    if 左括号:
        stack.append(char)
    else:
        if not stack or stack.pop() != 匹配:
            return False
```

### 2. 单调栈模板
```python
# 模板：单调栈
stack = []
for i, num in enumerate(nums):
    while stack and 条件:
        # 处理栈顶元素
        stack.pop()
    stack.append(i)
```

### 3. 辅助栈模板
```python
# 模板：辅助栈存额外信息
stack = []
aux_stack = []  # 辅助栈
```

---

## 📝 刷题检查清单

- [ ] 有效括号：能快速写出栈匹配代码
- [ ] 最小栈：能想到辅助栈存最小值
- [ ] 每日温度：能想到单调递减栈
- [ ] 最大矩形：能想到单调递增栈，计算面积
- [ ] 字符串解码：能想到栈处理括号

---

## 🎓 总结

**栈 = 后进先出 + 单调栈 + 辅助栈**
- 括号匹配：左入右出
- 单调栈：维护最值
- 辅助栈：存额外信息

**核心模式**：
1. 括号匹配（有效括号）
2. 辅助栈（最小栈）
3. 单调递减栈（每日温度）
4. 单调递增栈（最大矩形）
5. 栈处理表达式（字符串解码）
