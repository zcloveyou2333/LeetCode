# 15_动态规划 - 快速掌握

## 🎯 动态规划核心思想
**一句话总结**：状态定义、状态转移、边界条件，将大问题分解为小问题

**使用场景**：
- 一维DP：爬楼梯、打家劫舍、最大子数组和
- 背包DP：零钱兑换、完全平方数、分割等和子集
- 字符串DP：单词拆分、最长有效括号

---

## 📚 题目快速讲解

### 070. 爬楼梯 ⭐⭐⭐⭐⭐
**核心思路**：DP，`dp[i] = dp[i-1] + dp[i-2]`，斐波那契数列

**记忆模板**：
```python
def climbStairs(n):
    if n <= 2:
        return n
    
    dp = [0] * (n + 1)
    dp[1] = 1
    dp[2] = 2
    
    for i in range(3, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    
    return dp[n]

# 空间优化
def climbStairs(n):
    if n <= 2:
        return n
    
    prev2, prev1 = 1, 2
    for i in range(3, n + 1):
        curr = prev1 + prev2
        prev2, prev1 = prev1, curr
    
    return prev1
```

**关键点**：
- **状态定义**：`dp[i]` 表示到第i阶的方法数
- **状态转移**：`dp[i] = dp[i-1] + dp[i-2]`
- **边界条件**：`dp[1] = 1, dp[2] = 2`
- **空间优化**：只需要两个变量

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 198. 打家劫舍 ⭐⭐⭐⭐⭐
**核心思路**：一维DP，`dp[i] = max(dp[i-1], dp[i-2] + nums[i])`

**记忆模板**：
```python
def rob(nums):
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    
    dp = [0] * len(nums)
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])
    
    for i in range(2, len(nums)):
        dp[i] = max(dp[i-1], dp[i-2] + nums[i])
    
    return dp[-1]

# 空间优化
def rob(nums):
    prev2, prev1 = 0, 0
    for num in nums:
        curr = max(prev1, prev2 + num)
        prev2, prev1 = prev1, curr
    return prev1
```

**关键点**：
- **状态定义**：`dp[i]` 表示到第i个房子的最大金额
- **状态转移**：不偷当前（`dp[i-1]`）或偷当前（`dp[i-2] + nums[i]`）
- **边界条件**：`dp[0] = nums[0], dp[1] = max(nums[0], nums[1])`

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 053. 最大子数组和 ⭐⭐⭐⭐⭐
**核心思路**：DP/贪心，`dp[i] = max(nums[i], dp[i-1] + nums[i])`

**记忆模板**：
```python
def maxSubArray(nums):
    dp = nums[0]
    max_sum = nums[0]
    
    for i in range(1, len(nums)):
        dp = max(nums[i], dp + nums[i])
        max_sum = max(max_sum, dp)
    
    return max_sum
```

**关键点**：
- **状态定义**：`dp[i]` 表示以i结尾的最大子数组和
- **状态转移**：重新开始（`nums[i]`）或继续累加（`dp[i-1] + nums[i]`）
- **贪心思想**：如果当前和小于0，重新开始

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 300. 最长递增子序列 ⭐⭐⭐⭐⭐
**核心思路**：一维DP，`dp[i] = max(dp[j]) + 1` where `nums[j] < nums[i]`

**记忆模板**：
```python
def lengthOfLIS(nums):
    dp = [1] * len(nums)
    
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    
    return max(dp)
```

**关键点**：
- **状态定义**：`dp[i]` 表示以i结尾的最长递增子序列长度
- **状态转移**：遍历前面的元素，如果`nums[j] < nums[i]`，更新`dp[i]`
- **初始化**：所有`dp[i] = 1`

**时间复杂度**：O(n²) | **空间复杂度**：O(n)

---

### 322. 零钱兑换 ⭐⭐⭐⭐⭐
**核心思路**：完全背包DP，`dp[i] = min(dp[i], dp[i-coin] + 1)`

**记忆模板**：
```python
def coinChange(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i-coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1
```

**关键点**：
- **状态定义**：`dp[i]` 表示凑成金额i的最少硬币数
- **完全背包**：每个硬币可以用多次
- **状态转移**：`dp[i] = min(dp[i], dp[i-coin] + 1)`
- **初始化**：`dp[0] = 0`，其他为无穷大

**时间复杂度**：O(amount * n) | **空间复杂度**：O(amount)

---

### 139. 单词拆分 ⭐⭐⭐⭐
**核心思路**：一维DP，`dp[i]`表示前i个字符能否拆分

**记忆模板**：
```python
def wordBreak(s, wordDict):
    word_set = set(wordDict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    return dp[len(s)]
```

**关键点**：
- **状态定义**：`dp[i]` 表示前i个字符能否拆分
- **状态转移**：如果`dp[j]`为True且`s[j:i]`在字典中，则`dp[i] = True`
- **初始化**：`dp[0] = True`（空字符串）

**时间复杂度**：O(n²) | **空间复杂度**：O(n)

---

### 152. 乘积最大子数组 ⭐⭐⭐⭐⭐
**核心思路**：一维DP，同时维护最大值和最小值（负数×负数=正数）

**记忆模板**：
```python
def maxProduct(nums):
    max_prod = min_prod = result = nums[0]
    
    for i in range(1, len(nums)):
        if nums[i] < 0:
            max_prod, min_prod = min_prod, max_prod
        
        max_prod = max(nums[i], max_prod * nums[i])
        min_prod = min(nums[i], min_prod * nums[i])
        
        result = max(result, max_prod)
    
    return result
```

**关键点**：
- **同时维护**：最大值和最小值
- **负数处理**：遇到负数时交换最大值和最小值
- **状态转移**：
  - `max_prod = max(nums[i], max_prod * nums[i])`
  - `min_prod = min(nums[i], min_prod * nums[i])`

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

## 🧠 快速记忆口诀

1. **爬楼梯**：斐波那契，`dp[i] = dp[i-1] + dp[i-2]`
2. **打家劫舍**：相邻不能选，`dp[i] = max(dp[i-1], dp[i-2] + nums[i])`
3. **最大子数组和**：要么重新开始要么累加
4. **最长递增子序列**：遍历前面，`dp[i] = max(dp[j]) + 1`
5. **零钱兑换**：完全背包，`dp[i] = min(dp[i], dp[i-coin] + 1)`
6. **单词拆分**：`dp[j] && wordDict.contains(s[j:i])`
7. **乘积最大**：同时维护最大最小值

---

## 💡 动态规划常用技巧

### 1. 一维DP模板
```python
# 模板：一维DP
dp = [初始值] * n
for i in range(1, n):
    dp[i] = 状态转移方程
return dp[n-1]
```

### 2. 背包DP模板
```python
# 模板：完全背包
dp = [初始值] * (amount + 1)
dp[0] = 0
for coin in coins:
    for i in range(coin, amount + 1):
        dp[i] = min/max(dp[i], dp[i-coin] + value)
```

### 3. 状态转移方程
```python
# 常见模式
dp[i] = max/min(dp[i-1], dp[i-2] + nums[i])  # 打家劫舍
dp[i] = max(dp[j]) + 1 where nums[j] < nums[i]  # LIS
dp[i] = min(dp[i], dp[i-coin] + 1)  # 零钱兑换
```

---

## 📝 其他题目快速参考

- **032. 最长有效括号**：`dp[i]`表示以i结尾的最长有效括号
- **416. 分割等和子集**：0-1背包，`dp[i]`表示能否凑成i
- **279. 完全平方数**：完全背包，`dp[i] = min(dp[i], dp[i-j*j] + 1)`

---

## 📝 刷题检查清单

- [ ] 爬楼梯：能快速写出状态转移方程
- [ ] 打家劫舍：能想到相邻不能选
- [ ] 最大子数组和：能想到DP/贪心
- [ ] 最长递增子序列：能想到遍历前面元素
- [ ] 零钱兑换：能想到完全背包DP
- [ ] 单词拆分：能想到`dp[j] && wordDict.contains`
- [ ] 乘积最大：能想到同时维护最大最小值

---

## 🎓 总结

**动态规划 = 状态定义 + 状态转移 + 边界条件**
- 一维DP：爬楼梯、打家劫舍、最大子数组和
- 背包DP：零钱兑换、完全平方数
- 字符串DP：单词拆分、最长有效括号

**核心模式**：
1. 一维DP（爬楼梯、打家劫舍）
2. 完全背包（零钱兑换）
3. 最长子序列（LIS）
4. 同时维护最值（乘积最大）
