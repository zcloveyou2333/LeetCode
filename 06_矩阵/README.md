# 06_矩阵 - 快速掌握

## 🎯 矩阵核心思想
**一句话总结**：矩阵遍历、旋转、搜索，注意边界处理

**使用场景**：
- 矩阵遍历：螺旋矩阵、层序遍历
- 矩阵操作：旋转、置零
- 矩阵搜索：二分查找、从特殊位置开始

---

## 📚 题目快速讲解

### 073. 矩阵置零 ⭐⭐⭐⭐
**核心思路**：用第一行第一列作为标记，最后处理

**记忆模板**：
```python
m, n = len(matrix), len(matrix[0])
first_row_zero = any(matrix[0][j] == 0 for j in range(n))
first_col_zero = any(matrix[i][0] == 0 for i in range(m))

# 用第一行第一列标记
for i in range(1, m):
    for j in range(1, n):
        if matrix[i][j] == 0:
            matrix[i][0] = 0  # 标记第一列
            matrix[0][j] = 0  # 标记第一行

# 根据标记置零
for i in range(1, m):
    for j in range(1, n):
        if matrix[i][0] == 0 or matrix[0][j] == 0:
            matrix[i][j] = 0

# 处理第一行第一列
if first_row_zero:
    for j in range(n):
        matrix[0][j] = 0
if first_col_zero:
    for i in range(m):
        matrix[i][0] = 0
```

**关键点**：
- **用第一行第一列作为标记**：节省空间
- **先记录**：记录第一行第一列是否有0
- **标记**：遍历矩阵，用第一行第一列标记
- **置零**：根据标记置零
- **最后处理**：处理第一行第一列

**时间复杂度**：O(m*n) | **空间复杂度**：O(1)

---

### 054. 螺旋矩阵 ⭐⭐⭐⭐
**核心思路**：四个方向遍历，维护四个边界

**记忆模板**：
```python
top, bottom = 0, len(matrix) - 1
left, right = 0, len(matrix[0]) - 1
result = []

while top <= bottom and left <= right:
    # 从左到右
    for j in range(left, right + 1):
        result.append(matrix[top][j])
    top += 1
    
    # 从上到下
    for i in range(top, bottom + 1):
        result.append(matrix[i][right])
    right -= 1
    
    # 从右到左（需要检查）
    if top <= bottom:
        for j in range(right, left - 1, -1):
            result.append(matrix[bottom][j])
        bottom -= 1
    
    # 从下到上（需要检查）
    if left <= right:
        for i in range(bottom, top - 1, -1):
            result.append(matrix[i][left])
        left += 1

return result
```

**关键点**：
- **四个边界**：`top, bottom, left, right`
- **四个方向**：右→下→左→上
- **边界检查**：左和上需要检查 `top <= bottom` 和 `left <= right`
- 每完成一个方向，更新对应边界

**时间复杂度**：O(m*n) | **空间复杂度**：O(1) 不考虑结果数组

---

### 048. 旋转图像 ⭐⭐⭐⭐
**核心思路**：转置 + 水平翻转，或四角交换

**记忆模板**：
```python
# 方法1：转置 + 水平翻转
n = len(matrix)

# 转置
for i in range(n):
    for j in range(i, n):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

# 水平翻转
for i in range(n):
    for j in range(n // 2):
        matrix[i][j], matrix[i][n-1-j] = matrix[i][n-1-j], matrix[i][j]

# 方法2：四角交换（更直观）
n = len(matrix)
for i in range(n // 2):
    for j in range(i, n - 1 - i):
        temp = matrix[i][j]
        matrix[i][j] = matrix[n-1-j][i]
        matrix[n-1-j][i] = matrix[n-1-i][n-1-j]
        matrix[n-1-i][n-1-j] = matrix[j][n-1-i]
        matrix[j][n-1-i] = temp
```

**关键点**：
- **方法1**：转置（对角线交换）+ 水平翻转
- **方法2**：四角交换，`(i,j) → (n-1-j,i) → (n-1-i,n-1-j) → (j,n-1-i) → (i,j)`
- 顺时针旋转90度

**时间复杂度**：O(n²) | **空间复杂度**：O(1)

---

### 240. 搜索二维矩阵II ⭐⭐⭐⭐
**核心思路**：从右上角开始搜索，大则下移，小则左移

**记忆模板**：
```python
if not matrix or not matrix[0]:
    return False

m, n = len(matrix), len(matrix[0])
i, j = 0, n - 1  # 从右上角开始

while i < m and j >= 0:
    if matrix[i][j] == target:
        return True
    elif matrix[i][j] > target:
        j -= 1  # 大了，左移
    else:
        i += 1  # 小了，下移

return False
```

**关键点**：
- **从右上角开始**：`(0, n-1)`
- **搜索规则**：
  - 等于target：找到
  - 大于target：左移（`j -= 1`）
  - 小于target：下移（`i += 1`）
- **为什么从右上角**：可以排除一行或一列

**时间复杂度**：O(m+n) | **空间复杂度**：O(1)

---

## 🧠 快速记忆口诀

1. **矩阵置零**：第一行第一列做标记，最后处理
2. **螺旋矩阵**：四个边界，四个方向，注意检查
3. **旋转图像**：转置+翻转，或四角交换
4. **搜索矩阵**：右上角开始，大左移小下移

---

## 💡 矩阵常用技巧

### 1. 边界标记模板
```python
# 模板：用第一行第一列标记
first_row = 检查第一行
first_col = 检查第一列

# 用第一行第一列标记
# 根据标记处理
# 最后处理第一行第一列
```

### 2. 螺旋遍历模板
```python
# 模板：四个边界，四个方向
top, bottom, left, right = 0, m-1, 0, n-1
while top <= bottom and left <= right:
    # 右 → 下 → 左 → 上
    # 更新边界
```

### 3. 矩阵旋转模板
```python
# 模板：转置 + 翻转
# 或四角交换
```

---

## 📝 刷题检查清单

- [ ] 矩阵置零：能想到用第一行第一列标记
- [ ] 螺旋矩阵：能想到四个边界四个方向
- [ ] 旋转图像：能想到转置+翻转或四角交换
- [ ] 搜索矩阵：能想到从右上角开始搜索

---

## 🎓 总结

**矩阵 = 遍历 + 操作 + 搜索**
- 遍历：螺旋矩阵
- 操作：置零、旋转
- 搜索：从特殊位置开始

**四种模式**：
1. 边界标记（矩阵置零）
2. 螺旋遍历（螺旋矩阵）
3. 转置翻转（旋转图像）
4. 特殊位置搜索（搜索矩阵）
