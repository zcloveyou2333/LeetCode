# 11_二分查找 - 快速掌握

## 🎯 二分查找核心思想
**一句话总结**：左闭右闭、左闭右开，注意边界，有序数组查找

**使用场景**：
- 有序数组查找：搜索插入位置、查找边界
- 旋转数组：搜索旋转排序数组、找最小值
- 二维矩阵：搜索二维矩阵

---

## 📚 题目快速讲解

### 035. 搜索插入位置 ⭐⭐⭐⭐⭐
**核心思路**：二分查找模板，左闭右闭

**记忆模板**：
```python
def searchInsert(nums, target):
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return left  # 没找到，返回插入位置
```

**关键点**：
- **左闭右闭**：`left <= right`，`right = mid - 1`
- **计算mid**：`mid = left + (right - left) // 2` 防止溢出
- **返回left**：没找到时，left就是插入位置

**时间复杂度**：O(log n) | **空间复杂度**：O(1)

---

### 034. 在排序数组中查找元素的第一个和最后一个位置 ⭐⭐⭐⭐⭐
**核心思路**：两次二分，分别找左边界和右边界

**记忆模板**：
```python
def searchRange(nums, target):
    def findLeft(nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return left if left < len(nums) and nums[left] == target else -1
    
    def findRight(nums, target):
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[mid] <= target:
                left = mid + 1
            else:
                right = mid - 1
        return right if right >= 0 and nums[right] == target else -1
    
    left_bound = findLeft(nums, target)
    if left_bound == -1:
        return [-1, -1]
    right_bound = findRight(nums, target)
    return [left_bound, right_bound]
```

**关键点**：
- **找左边界**：`nums[mid] < target` 时 `left = mid + 1`，否则 `right = mid - 1`
- **找右边界**：`nums[mid] <= target` 时 `left = mid + 1`，否则 `right = mid - 1`
- **区别**：右边界判断用 `<=`，左边界用 `<`

**时间复杂度**：O(log n) | **空间复杂度**：O(1)

---

### 033. 搜索旋转排序数组 ⭐⭐⭐⭐⭐
**核心思路**：判断mid在左半段还是右半段，然后二分

**记忆模板**：
```python
def search(nums, target):
    left, right = 0, len(nums) - 1
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return mid
        
        # 判断mid在左半段还是右半段
        if nums[mid] >= nums[left]:  # 左半段有序
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:  # 右半段有序
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    
    return -1
```

**关键点**：
- **判断mid位置**：`nums[mid] >= nums[left]` 在左半段
- **左半段有序**：`nums[left] <= target < nums[mid]` 在左半段
- **右半段有序**：`nums[mid] < target <= nums[right]` 在右半段

**时间复杂度**：O(log n) | **空间复杂度**：O(1)

---

### 153. 寻找旋转排序数组中的最小值 ⭐⭐⭐⭐
**核心思路**：二分查找，比较mid和right

**记忆模板**：
```python
def findMin(nums):
    left, right = 0, len(nums) - 1
    
    while left < right:
        mid = left + (right - left) // 2
        
        if nums[mid] > nums[right]:  # 最小值在右半段
            left = mid + 1
        else:  # 最小值在左半段（包括mid）
            right = mid
    
    return nums[left]
```

**关键点**：
- **比较mid和right**：`nums[mid] > nums[right]` 说明最小值在右半段
- **注意**：`right = mid` 不是 `mid - 1`，因为mid可能是最小值
- **终止条件**：`left < right`，不是 `<=`

**时间复杂度**：O(log n) | **空间复杂度**：O(1)

---

## 🧠 快速记忆口诀

1. **搜索插入位置**：左闭右闭，返回left
2. **查找边界**：两次二分，左边界用<，右边界用<=
3. **旋转数组搜索**：判断mid位置，然后二分
4. **找最小值**：比较mid和right，大则右移

---

## 💡 二分查找常用技巧

### 1. 左闭右闭模板
```python
# 模板：左闭右闭
left, right = 0, len(nums) - 1
while left <= right:
    mid = left + (right - left) // 2
    if nums[mid] == target:
        return mid
    elif nums[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
```

### 2. 左闭右开模板
```python
# 模板：左闭右开
left, right = 0, len(nums)
while left < right:
    mid = left + (right - left) // 2
    if nums[mid] < target:
        left = mid + 1
    else:
        right = mid
```

### 3. 查找边界模板
```python
# 左边界：nums[mid] < target 时 left = mid + 1
# 右边界：nums[mid] <= target 时 left = mid + 1
```

---

## 📝 其他题目快速参考

- **074. 搜索二维矩阵**：二维转一维，或两次二分
- **004. 寻找中位数**：转化为找第k小的数，每次排除k/2个

---

## 📝 刷题检查清单

- [ ] 搜索插入位置：能快速写出左闭右闭模板
- [ ] 查找边界：能想到两次二分，区分左右边界
- [ ] 旋转数组搜索：能想到判断mid位置
- [ ] 找最小值：能想到比较mid和right

---

## 🎓 总结

**二分查找 = 有序数组 + 边界处理**
- 左闭右闭：`left <= right`，`right = mid - 1`
- 左闭右开：`left < right`，`right = mid`
- 查找边界：左边界用`<`，右边界用`<=`

**核心模式**：
1. 标准二分（搜索插入位置）
2. 查找边界（第一个和最后一个位置）
3. 旋转数组（搜索旋转数组、找最小值）
