# 05_普通数组 - 快速掌握

## 🎯 普通数组核心思想
**一句话总结**：数组操作技巧、区间合并、原地算法

**使用场景**：
- 数组操作：轮转、乘积、缺失数
- 区间问题：合并区间
- 动态规划：最大子数组和

---

## 📚 题目快速讲解

### 053. 最大子数组和 ⭐⭐⭐⭐⭐
**核心思路**：动态规划/贪心，`dp[i] = max(nums[i], dp[i-1] + nums[i])`

**记忆模板**：
```python
# 方法1：动态规划
dp = nums[0]
max_sum = nums[0]

for i in range(1, len(nums)):
    dp = max(nums[i], dp + nums[i])  # 要么重新开始，要么继续累加
    max_sum = max(max_sum, dp)

return max_sum

# 方法2：贪心（空间优化）
current_sum = nums[0]
max_sum = nums[0]

for i in range(1, len(nums)):
    if current_sum < 0:  # 如果当前和小于0，重新开始
        current_sum = nums[i]
    else:
        current_sum += nums[i]
    max_sum = max(max_sum, current_sum)

return max_sum
```

**关键点**：
- **状态定义**：`dp[i]` 表示以i结尾的最大子数组和
- **状态转移**：要么重新开始（`nums[i]`），要么继续累加（`dp[i-1] + nums[i]`）
- **贪心思想**：如果当前和小于0，重新开始（因为负数只会让和更小）

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 056. 合并区间 ⭐⭐⭐⭐
**核心思路**：按start排序，比较end，合并重叠区间

**记忆模板**：
```python
intervals.sort(key=lambda x: x[0])  # 按start排序
merged = [intervals[0]]

for current in intervals[1:]:
    last = merged[-1]
    
    if current[0] <= last[1]:  # 重叠：当前start <= 上一个end
        last[1] = max(last[1], current[1])  # 合并：取较大的end
    else:
        merged.append(current)  # 不重叠，直接添加

return merged
```

**关键点**：
- **先排序**：按start排序，方便合并
- **判断重叠**：`current[0] <= last[1]`
- **合并方式**：`last[1] = max(last[1], current[1])`

**时间复杂度**：O(n log n) | **空间复杂度**：O(n)

---

### 189. 轮转数组 ⭐⭐⭐⭐
**核心思路**：三次反转，`reverse(0, n-k-1)` → `reverse(n-k, n-1)` → `reverse(0, n-1)`

**记忆模板**：
```python
def reverse(nums, start, end):
    while start < end:
        nums[start], nums[end] = nums[end], nums[start]
        start += 1
        end -= 1

n = len(nums)
k = k % n  # 处理k大于n的情况

# 三次反转
reverse(nums, 0, n - k - 1)  # 反转前n-k个
reverse(nums, n - k, n - 1)  # 反转后k个
reverse(nums, 0, n - 1)  # 整体反转

return nums
```

**关键点**：
- **三次反转技巧**：先反转前n-k个，再反转后k个，最后整体反转
- **处理k>n**：`k = k % n`
- 原地算法，O(1)空间

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 238. 除了自身以外数组的乘积 ⭐⭐⭐⭐
**核心思路**：左右乘积列表，`result[i] = left[i] * right[i]`

**记忆模板**：
```python
n = len(nums)
result = [1] * n

# 计算左乘积
left_product = 1
for i in range(n):
    result[i] = left_product
    left_product *= nums[i]

# 计算右乘积
right_product = 1
for i in range(n - 1, -1, -1):
    result[i] *= right_product
    right_product *= nums[i]

return result
```

**关键点**：
- **两次遍历**：第一次计算左乘积，第二次计算右乘积
- **左乘积**：`result[i] = nums[0] * nums[1] * ... * nums[i-1]`
- **右乘积**：`result[i] *= nums[i+1] * nums[i+2] * ... * nums[n-1]`
- 最终结果 = 左乘积 × 右乘积

**时间复杂度**：O(n) | **空间复杂度**：O(1) 不考虑结果数组

---

### 041. 缺失的第一个正数 ⭐⭐⭐⭐⭐
**核心思路**：原地哈希，将数字放到对应索引位置

**记忆模板**：
```python
n = len(nums)

# 将数字放到对应位置：nums[i] 应该放在索引 nums[i] - 1
for i in range(n):
    # 不断交换，直到数字在正确位置或无法放置
    while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
        nums[nums[i] - 1], nums[i] = nums[i], nums[nums[i] - 1]

# 找第一个不在正确位置的数字
for i in range(n):
    if nums[i] != i + 1:
        return i + 1

return n + 1  # 都在正确位置，返回n+1
```

**关键点**：
- **原地哈希**：利用数组本身作为哈希表
- **放置规则**：`nums[i]` 应该放在索引 `nums[i] - 1`
- **交换条件**：`1 <= nums[i] <= n` 且 `nums[nums[i] - 1] != nums[i]`
- 遍历找第一个不在正确位置的数字

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

## 🧠 快速记忆口诀

1. **最大子数组和**：DP/贪心，要么重新开始要么累加
2. **合并区间**：排序后比较end，重叠就合并
3. **轮转数组**：三次反转，前n-k、后k、整体
4. **数组乘积**：左右乘积列表，两次遍历
5. **缺失正数**：原地哈希，数字放到对应位置

---

## 💡 普通数组常用技巧

### 1. 动态规划模板
```python
# 模板：一维DP
dp = [初始值] * n
for i in range(1, n):
    dp[i] = max/min(dp[i-1] + nums[i], nums[i])
```

### 2. 区间合并模板
```python
# 模板：排序 + 比较end
intervals.sort(key=lambda x: x[0])
merged = [intervals[0]]
for current in intervals[1:]:
    if current[0] <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], current[1])
    else:
        merged.append(current)
```

### 3. 原地算法模板
```python
# 模板：利用数组本身作为哈希表
for i in range(n):
    while 条件:
        # 交换元素到正确位置
```

---

## 📝 刷题检查清单

- [ ] 最大子数组和：能想到DP/贪心，状态转移方程
- [ ] 合并区间：能想到排序+比较end
- [ ] 轮转数组：能想到三次反转技巧
- [ ] 数组乘积：能想到左右乘积列表
- [ ] 缺失正数：能想到原地哈希

---

## 🎓 总结

**普通数组 = 数组操作技巧集合**
- 动态规划：最大子数组和
- 区间合并：排序+比较
- 原地算法：轮转、乘积、缺失数

**五种模式**：
1. DP/贪心（最大子数组和）
2. 排序+合并（合并区间）
3. 反转技巧（轮转数组）
4. 左右遍历（数组乘积）
5. 原地哈希（缺失正数）
