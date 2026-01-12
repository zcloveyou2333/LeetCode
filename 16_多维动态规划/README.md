# 16_多维动态规划 - 快速掌握

## 🎯 多维动态规划核心思想
**一句话总结**：二维DP，路径、字符串匹配，状态定义扩展到二维

**使用场景**：
- 路径问题：不同路径、最小路径和
- 字符串匹配：最长回文子串、最长公共子序列、编辑距离

---

## 📚 题目快速讲解

### 062. 不同路径 ⭐⭐⭐⭐
**核心思路**：二维DP，`dp[i][j] = dp[i-1][j] + dp[i][j-1]`

**记忆模板**：
```python
def uniquePaths(m, n):
    dp = [[1] * n for _ in range(m)]
    
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    
    return dp[m-1][n-1]

# 空间优化
def uniquePaths(m, n):
    dp = [1] * n
    for i in range(1, m):
        for j in range(1, n):
            dp[j] += dp[j-1]
    return dp[n-1]
```

**关键点**：
- **状态定义**：`dp[i][j]` 表示到(i,j)的路径数
- **状态转移**：只能向右或向下，`dp[i][j] = dp[i-1][j] + dp[i][j-1]`
- **初始化**：第一行第一列都是1
- **空间优化**：只需要一维数组

**时间复杂度**：O(m*n) | **空间复杂度**：O(n)

---

### 064. 最小路径和 ⭐⭐⭐⭐
**核心思路**：二维DP，`dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + grid[i][j]`

**记忆模板**：
```python
def minPathSum(grid):
    m, n = len(grid), len(grid[0])
    dp = [[0] * n for _ in range(m)]
    
    # 初始化第一行第一列
    dp[0][0] = grid[0][0]
    for i in range(1, m):
        dp[i][0] = dp[i-1][0] + grid[i][0]
    for j in range(1, n):
        dp[0][j] = dp[0][j-1] + grid[0][j]
    
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + grid[i][j]
    
    return dp[m-1][n-1]
```

**关键点**：
- **状态定义**：`dp[i][j]` 表示到(i,j)的最小路径和
- **状态转移**：取上方和左方的最小值，加上当前值
- **初始化**：第一行第一列累加

**时间复杂度**：O(m*n) | **空间复杂度**：O(m*n)

---

### 005. 最长回文子串 ⭐⭐⭐⭐⭐
**核心思路**：二维DP，`dp[i][j]`表示s[i:j]是否是回文

**记忆模板**：
```python
def longestPalindrome(s):
    n = len(s)
    dp = [[False] * n for _ in range(n)]
    start = 0
    max_len = 1
    
    # 单个字符都是回文
    for i in range(n):
        dp[i][i] = True
    
    # 两个字符
    for i in range(n - 1):
        if s[i] == s[i+1]:
            dp[i][i+1] = True
            start = i
            max_len = 2
    
    # 长度>=3
    for length in range(3, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if s[i] == s[j] and dp[i+1][j-1]:
                dp[i][j] = True
                start = i
                max_len = length
    
    return s[start:start+max_len]
```

**关键点**：
- **状态定义**：`dp[i][j]` 表示s[i:j]是否是回文
- **状态转移**：`dp[i][j] = (s[i] == s[j]) && dp[i+1][j-1]`
- **初始化**：单个字符是回文，两个字符判断是否相等
- **遍历顺序**：按长度从小到大

**时间复杂度**：O(n²) | **空间复杂度**：O(n²)

---

### 1143. 最长公共子序列 ⭐⭐⭐⭐⭐
**核心思路**：二维DP，经典LCS，`dp[i][j]`表示text1[0:i]和text2[0:j]的LCS

**记忆模板**：
```python
def longestCommonSubsequence(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp[m][n]
```

**关键点**：
- **状态定义**：`dp[i][j]` 表示text1[0:i]和text2[0:j]的LCS长度
- **状态转移**：
  - 相等：`dp[i][j] = dp[i-1][j-1] + 1`
  - 不等：`dp[i][j] = max(dp[i-1][j], dp[i][j-1])`
- **初始化**：第一行第一列都是0

**时间复杂度**：O(m*n) | **空间复杂度**：O(m*n)

---

### 072. 编辑距离 ⭐⭐⭐⭐⭐
**核心思路**：二维DP，三种操作的最小值

**记忆模板**：
```python
def minDistance(word1, word2):
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # 初始化
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]  # 不需要操作
            else:
                dp[i][j] = min(
                    dp[i-1][j] + 1,      # 删除
                    dp[i][j-1] + 1,      # 插入
                    dp[i-1][j-1] + 1     # 替换
                )
    
    return dp[m][n]
```

**关键点**：
- **状态定义**：`dp[i][j]` 表示word1[0:i]到word2[0:j]的编辑距离
- **三种操作**：
  - 删除：`dp[i-1][j] + 1`
  - 插入：`dp[i][j-1] + 1`
  - 替换：`dp[i-1][j-1] + 1`
- **初始化**：第一行第一列是删除/插入操作数

**时间复杂度**：O(m*n) | **空间复杂度**：O(m*n)

---

## 🧠 快速记忆口诀

1. **不同路径**：只能向右向下，`dp[i][j] = dp[i-1][j] + dp[i][j-1]`
2. **最小路径和**：取上方左方最小值，加上当前值
3. **最长回文**：`dp[i][j] = (s[i]==s[j]) && dp[i+1][j-1]`
4. **LCS**：相等+1，不等取max
5. **编辑距离**：三种操作的最小值

---

## 💡 多维动态规划常用技巧

### 1. 二维DP模板
```python
# 模板：二维DP
dp = [[初始值] * n for _ in range(m)]
for i in range(1, m):
    for j in range(1, n):
        dp[i][j] = 状态转移方程
return dp[m-1][n-1]
```

### 2. 路径问题模板
```python
# 模板：路径问题
dp[i][j] = dp[i-1][j] + dp[i][j-1]  # 不同路径
dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + grid[i][j]  # 最小路径和
```

### 3. 字符串匹配模板
```python
# 模板：字符串匹配
if s1[i] == s2[j]:
    dp[i][j] = dp[i-1][j-1] + 1
else:
    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
```

---

## 📝 刷题检查清单

- [ ] 不同路径：能快速写出二维DP代码
- [ ] 最小路径和：能想到取最小值加上当前值
- [ ] 最长回文：能想到`dp[i][j] = (s[i]==s[j]) && dp[i+1][j-1]`
- [ ] LCS：能想到相等+1，不等取max
- [ ] 编辑距离：能想到三种操作的最小值

---

## 🎓 总结

**多维动态规划 = 二维DP + 路径 + 字符串匹配**
- 路径问题：不同路径、最小路径和
- 字符串匹配：最长回文、LCS、编辑距离

**核心模式**：
1. 路径DP（不同路径、最小路径和）
2. 回文DP（最长回文子串）
3. 字符串匹配DP（LCS、编辑距离）
