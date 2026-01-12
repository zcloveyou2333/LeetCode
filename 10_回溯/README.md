# 10_回溯 - 快速掌握

## 🎯 回溯核心思想
**一句话总结**：递归+撤销选择，模板固定，尝试所有可能

**使用场景**：
- 排列组合：全排列、子集、组合
- 搜索问题：单词搜索、N皇后
- 分割问题：分割回文串、括号生成

---

## 📚 题目快速讲解

### 046. 全排列 ⭐⭐⭐⭐⭐
**核心思路**：回溯模板，used数组标记已使用

**记忆模板**：
```python
def permute(nums):
    result = []
    path = []
    used = [False] * len(nums)
    
    def backtrack():
        if len(path) == len(nums):  # 终止条件
            result.append(path[:])  # 注意要复制
            return
        
        for i in range(len(nums)):
            if used[i]:  # 跳过已使用的
                continue
            
            # 做选择
            path.append(nums[i])
            used[i] = True
            
            # 递归
            backtrack()
            
            # 撤销选择
            path.pop()
            used[i] = False
    
    backtrack()
    return result
```

**关键点**：
- **回溯模板**：做选择 → 递归 → 撤销选择
- **used数组**：标记哪些元素已使用
- **终止条件**：路径长度等于数组长度
- **注意复制**：`result.append(path[:])` 而不是 `path`

**时间复杂度**：O(n! * n) | **空间复杂度**：O(n)

---

### 078. 子集 ⭐⭐⭐⭐
**核心思路**：回溯，每个元素选或不选

**记忆模板**：
```python
def subsets(nums):
    result = []
    path = []
    
    def backtrack(start):
        result.append(path[:])  # 每个节点都是结果
        
        for i in range(start, len(nums)):
            # 做选择
            path.append(nums[i])
            
            # 递归（从i+1开始，避免重复）
            backtrack(i + 1)
            
            # 撤销选择
            path.pop()
    
    backtrack(0)
    return result
```

**关键点**：
- **每个节点都是结果**：不需要等到终止条件
- **从start开始**：避免重复，只考虑后面的元素
- **不需要used数组**：用start索引控制

**时间复杂度**：O(2^n * n) | **空间复杂度**：O(n)

---

### 039. 组合总和 ⭐⭐⭐⭐
**核心思路**：回溯+剪枝，可重复选择

**记忆模板**：
```python
def combinationSum(candidates, target):
    result = []
    path = []
    
    def backtrack(start, remain):
        if remain == 0:  # 终止条件
            result.append(path[:])
            return
        
        if remain < 0:  # 剪枝
            return
        
        for i in range(start, len(candidates)):
            # 做选择
            path.append(candidates[i])
            
            # 递归（从i开始，可重复）
            backtrack(i, remain - candidates[i])
            
            # 撤销选择
            path.pop()
    
    backtrack(0, target)
    return result
```

**关键点**：
- **可重复**：递归时从`i`开始，不是`i+1`
- **剪枝**：`remain < 0` 时提前返回
- **终止条件**：`remain == 0`

**时间复杂度**：O(2^n) | **空间复杂度**：O(target)

---

### 022. 括号生成 ⭐⭐⭐⭐
**核心思路**：回溯+合法性判断，左括号数≥右括号数

**记忆模板**：
```python
def generateParenthesis(n):
    result = []
    path = []
    
    def backtrack(left, right):
        if len(path) == 2 * n:  # 终止条件
            result.append(''.join(path))
            return
        
        # 可以加左括号
        if left < n:
            path.append('(')
            backtrack(left + 1, right)
            path.pop()
        
        # 可以加右括号（需要左括号数≥右括号数）
        if right < left:
            path.append(')')
            backtrack(left, right + 1)
            path.pop()
    
    backtrack(0, 0)
    return result
```

**关键点**：
- **合法性判断**：`right < left` 才能加右括号
- **两个选择**：加左括号或加右括号
- **终止条件**：路径长度等于2*n

**时间复杂度**：O(4^n / sqrt(n)) | **空间复杂度**：O(n)

---

### 051. N皇后 ⭐⭐⭐⭐⭐
**核心思路**：回溯+剪枝，列、主对角线、副对角线三个set记录

**记忆模板**：
```python
def solveNQueens(n):
    result = []
    board = [['.'] * n for _ in range(n)]
    cols = set()
    diag1 = set()  # 主对角线：row - col
    diag2 = set()  # 副对角线：row + col
    
    def backtrack(row):
        if row == n:  # 终止条件
            result.append([''.join(row) for row in board])
            return
        
        for col in range(n):
            # 剪枝：检查列、主对角线、副对角线
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            
            # 做选择
            board[row][col] = 'Q'
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            
            # 递归
            backtrack(row + 1)
            
            # 撤销选择
            board[row][col] = '.'
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
    
    backtrack(0)
    return result
```

**关键点**：
- **三个set记录**：列、主对角线、副对角线
- **对角线计算**：
  - 主对角线：`row - col`（常数）
  - 副对角线：`row + col`（常数）
- **剪枝**：检查三个set

**时间复杂度**：O(n!) | **空间复杂度**：O(n)

---

## 🧠 快速记忆口诀

1. **全排列**：回溯模板，used数组标记
2. **子集**：每个节点都是结果，从start开始
3. **组合总和**：可重复，从i开始递归
4. **括号生成**：左括号数≥右括号数
5. **N皇后**：三个set记录列和对角线

---

## 💡 回溯常用技巧

### 1. 回溯模板
```python
# 模板：回溯三步骤
def backtrack(path, choices):
    if 终止条件:
        result.append(path[:])  # 注意复制
        return
    
    for choice in choices:
        if 剪枝条件:
            continue
        
        # 做选择
        path.append(choice)
        
        # 递归
        backtrack(path, choices)
        
        # 撤销选择
        path.pop()
```

### 2. 去重技巧
```python
# 方法1：used数组
used = [False] * n

# 方法2：从start开始
for i in range(start, n):
    backtrack(i + 1)

# 方法3：排序+跳过重复
nums.sort()
if i > start and nums[i] == nums[i-1]:
    continue
```

### 3. 剪枝技巧
```python
# 提前返回
if 不满足条件:
    return

# 跳过不满足条件的
if 剪枝条件:
    continue
```

---

## 📝 其他题目快速参考

- **017. 电话号码字母组合**：回溯+字符串，每个数字对应多个字母
- **079. 单词搜索**：回溯+DFS，四个方向搜索
- **131. 分割回文串**：回溯+判断回文，分割字符串

---

## 📝 刷题检查清单

- [ ] 全排列：能快速写出回溯模板，used数组
- [ ] 子集：能想到每个节点都是结果
- [ ] 组合总和：能想到可重复，从i开始
- [ ] 括号生成：能想到合法性判断
- [ ] N皇后：能想到三个set记录

---

## 🎓 总结

**回溯 = 递归 + 撤销选择**
- 模板固定：做选择 → 递归 → 撤销选择
- 去重：used数组、start索引、排序跳过
- 剪枝：提前返回、跳过不满足条件

**核心模式**：
1. 回溯模板（全排列、子集）
2. 可重复选择（组合总和）
3. 合法性判断（括号生成）
4. 多条件剪枝（N皇后）
