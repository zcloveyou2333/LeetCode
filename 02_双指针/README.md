# 02_双指针 - 快速掌握

## 🎯 双指针核心思想
**一句话总结**：用两个指针在数组/链表中移动，降低时间复杂度

**使用场景**：
- 快慢指针：找中点、判环、删除倒数第N个
- 对撞指针：有序数组查找、盛水容器
- 滑动窗口：子串、子数组问题

---

## 📚 题目快速讲解

### 283. 移动零 ⭐⭐⭐
**核心思路**：快慢指针，快指针遍历，慢指针指向非零元素位置

**记忆模板**：
```python
slow = 0  # 慢指针：指向下一个非零元素应该放置的位置
for fast in range(len(nums)):  # 快指针遍历
    if nums[fast] != 0:
        nums[slow], nums[fast] = nums[fast], nums[slow]
        slow += 1
```

**关键点**：
- 快指针遍历所有元素
- 慢指针指向非零元素应该放的位置
- 遇到非零元素就交换

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 011. 盛最多水的容器 ⭐⭐⭐⭐
**核心思路**：对撞指针，谁小移谁，贪心思想

**记忆模板**：
```python
left, right = 0, len(height) - 1
max_area = 0

while left < right:
    area = min(height[left], height[right]) * (right - left)
    max_area = max(max_area, area)
    
    if height[left] < height[right]:
        left += 1  # 谁小移谁
    else:
        right -= 1

return max_area
```

**关键点**：
- 对撞指针从两端开始
- **谁小移谁**：因为移动大的不会让面积变大
- 贪心思想：每次移动都尝试更大的面积

**时间复杂度**：O(n) | **空间复杂度**：O(1)

---

### 015. 三数之和 ⭐⭐⭐⭐⭐
**核心思路**：排序 + 固定一个数，双指针找另外两个，注意去重

**记忆模板**：
```python
nums.sort()
result = []

for i in range(len(nums) - 2):
    # 去重：跳过重复的第一个数
    if i > 0 and nums[i] == nums[i-1]:
        continue
    
    left, right = i + 1, len(nums) - 1
    
    while left < right:
        total = nums[i] + nums[left] + nums[right]
        
        if total == 0:
            result.append([nums[i], nums[left], nums[right]])
            # 去重：跳过重复的left和right
            while left < right and nums[left] == nums[left+1]:
                left += 1
            while left < right and nums[right] == nums[right-1]:
                right -= 1
            left += 1
            right -= 1
        elif total < 0:
            left += 1
        else:
            right -= 1

return result
```

**关键点**：
- **先排序**：必须排序才能用双指针
- **固定第一个数**：遍历第一个数，双指针找另外两个
- **去重是关键**：三个位置都要去重
  - 第一个数：`if i > 0 and nums[i] == nums[i-1]: continue`
  - left和right：找到答案后跳过重复值

**时间复杂度**：O(n²) | **空间复杂度**：O(1) 不考虑结果数组

---

### 042. 接雨水 ⭐⭐⭐⭐⭐
**核心思路**：双指针，维护左右最大值，取较小值计算

**记忆模板**：
```python
left, right = 0, len(height) - 1
left_max, right_max = 0, 0
water = 0

while left < right:
    if height[left] < height[right]:
        # 处理左边
        if height[left] >= left_max:
            left_max = height[left]
        else:
            water += left_max - height[left]
        left += 1
    else:
        # 处理右边
        if height[right] >= right_max:
            right_max = height[right]
        else:
            water += right_max - height[right]
        right -= 1

return water
```

**关键点**：
- 对撞指针，从两端向中间
- 维护左右最大值：`left_max` 和 `right_max`
- **谁小处理谁**：因为小的那边决定了能接多少水
- 如果当前高度 >= 最大值，更新最大值；否则计算接水量

**时间复杂度**：O(n) | **空间复杂度**：O(1)

**替代方法**：单调栈（也常用）

---

## 🧠 快速记忆口诀

1. **移动零**：快慢指针，快遍历慢记录
2. **盛水容器**：对撞指针，谁小移谁
3. **三数之和**：排序固定，双指针找，去重要记牢
4. **接雨水**：对撞指针，维护左右最大值，谁小处理谁

---

## 💡 双指针常用技巧

### 1. 快慢指针模板
```python
# 模板：快指针遍历，慢指针记录位置
slow = 0
for fast in range(len(nums)):
    if 条件:
        nums[slow] = nums[fast]
        slow += 1
```

### 2. 对撞指针模板
```python
# 模板：从两端向中间
left, right = 0, len(nums) - 1
while left < right:
    if 条件:
        left += 1
    else:
        right -= 1
```

### 3. 三数之和模式
```python
# 模板：排序 + 固定一个 + 双指针
nums.sort()
for i in range(len(nums) - 2):
    # 去重
    if i > 0 and nums[i] == nums[i-1]:
        continue
    
    left, right = i + 1, len(nums) - 1
    while left < right:
        # 处理逻辑
        # 注意去重
```

---

## 📝 刷题检查清单

- [ ] 移动零：能快速写出快慢指针代码
- [ ] 盛水容器：能想到对撞指针，谁小移谁
- [ ] 三数之和：能想到排序+固定+双指针，注意去重
- [ ] 接雨水：能想到维护左右最大值，谁小处理谁

---

## 🎓 总结

**双指针 = 用两个指针降低复杂度**
- 快慢指针：O(n) 找中点、判环
- 对撞指针：O(n) 有序数组查找
- 组合使用：O(n²) 三数之和

**四种模式**：
1. 快慢指针（移动零）
2. 对撞指针（盛水容器、接雨水）
3. 排序+双指针（三数之和）
4. 维护最值+双指针（接雨水）
