# 08_二叉树 - 快速掌握

## 🎯 二叉树核心思想
**一句话总结**：递归、DFS、BFS、前中后序遍历，树的基础操作

**使用场景**：
- 遍历：前中后序、层序遍历
- 递归：构造、验证、路径问题
- BFS：层序遍历、右视图
- DFS：深度、直径、路径和

---

## 📚 题目快速讲解

### 102. 二叉树的层序遍历 ⭐⭐⭐⭐⭐
**核心思路**：BFS，队列+BFS，记录每层大小

**记忆模板**：
```python
from collections import deque

def levelOrder(root):
    if not root:
        return []
    
    queue = deque([root])
    result = []
    
    while queue:
        level_size = len(queue)  # 当前层的大小
        level = []
        
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        result.append(level)
    
    return result
```

**关键点**：
- **队列+BFS**：用队列存储节点
- **记录每层大小**：`level_size = len(queue)`
- **处理一层**：for循环处理当前层的所有节点
- 先处理完一层，再处理下一层

**时间复杂度**：O(n) | **空间复杂度**：O(n)

---

### 236. 二叉树的最近公共祖先 ⭐⭐⭐⭐⭐
**核心思路**：递归查找，左右都有返回则当前是LCA

**记忆模板**：
```python
def lowestCommonAncestor(root, p, q):
    if not root or root == p or root == q:
        return root
    
    left = lowestCommonAncestor(root.left, p, q)
    right = lowestCommonAncestor(root.right, p, q)
    
    if left and right:  # 左右都有返回，当前是LCA
        return root
    
    return left if left else right  # 只有一边有返回
```

**关键点**：
- **递归终止**：`not root` 或 `root == p` 或 `root == q`
- **递归查找**：左右子树分别查找
- **判断LCA**：
  - 左右都有返回 → 当前是LCA
  - 只有一边有返回 → 返回那一边的结果

**时间复杂度**：O(n) | **空间复杂度**：O(h)，h是树高

---

### 105. 从前序与中序遍历序列构造二叉树 ⭐⭐⭐⭐⭐
**核心思路**：前序确定根，中序确定左右子树范围

**记忆模板**：
```python
def buildTree(preorder, inorder):
    if not preorder or not inorder:
        return None
    
    root_val = preorder[0]  # 前序第一个是根
    root = TreeNode(root_val)
    
    # 在中序中找到根的位置
    root_idx = inorder.index(root_val)
    
    # 左子树：前序[1:root_idx+1]，中序[:root_idx]
    root.left = buildTree(preorder[1:root_idx+1], inorder[:root_idx])
    
    # 右子树：前序[root_idx+1:]，中序[root_idx+1:]
    root.right = buildTree(preorder[root_idx+1:], inorder[root_idx+1:])
    
    return root
```

**关键点**：
- **前序确定根**：`preorder[0]` 是根节点
- **中序确定范围**：找到根在中序中的位置，确定左右子树
- **递归构建**：分别构建左右子树
- **优化**：可以用哈希表记录中序索引，避免重复查找

**时间复杂度**：O(n) | **空间复杂度**：O(n)

---

### 124. 二叉树中的最大路径和 ⭐⭐⭐⭐⭐
**核心思路**：后序遍历，返回单边最大贡献，全局变量记录最大路径

**记忆模板**：
```python
def maxPathSum(root):
    max_sum = float('-inf')
    
    def max_gain(node):
        nonlocal max_sum
        if not node:
            return 0
        
        # 递归计算左右子树的最大贡献
        left_gain = max(max_gain(node.left), 0)  # 如果为负，不选
        right_gain = max(max_gain(node.right), 0)
        
        # 当前节点的最大路径和（经过当前节点）
        current_path = node.val + left_gain + right_gain
        
        # 更新全局最大路径和
        max_sum = max(max_sum, current_path)
        
        # 返回单边最大贡献（给父节点用）
        return node.val + max(left_gain, right_gain)
    
    max_gain(root)
    return max_sum
```

**关键点**：
- **后序遍历**：先处理左右子树，再处理当前节点
- **单边贡献**：返回给父节点的最大贡献（只能选一边）
- **全局最大**：经过当前节点的完整路径（可以选两边）
- **负数处理**：如果贡献为负，不选（`max(..., 0)`）

**时间复杂度**：O(n) | **空间复杂度**：O(h)

---

### 98. 验证二叉搜索树 ⭐⭐⭐⭐⭐
**核心思路**：中序遍历递增，或递归验证范围

**记忆模板**：
```python
# 方法1：中序遍历
def isValidBST(root):
    prev = None
    
    def inorder(node):
        nonlocal prev
        if not node:
            return True
        
        if not inorder(node.left):
            return False
        
        if prev is not None and node.val <= prev:
            return False
        prev = node.val
        
        return inorder(node.right)
    
    return inorder(root)

# 方法2：递归验证范围
def isValidBST(root):
    def validate(node, min_val, max_val):
        if not node:
            return True
        
        if node.val <= min_val or node.val >= max_val:
            return False
        
        return (validate(node.left, min_val, node.val) and 
                validate(node.right, node.val, max_val))
    
    return validate(root, float('-inf'), float('inf'))
```

**关键点**：
- **方法1**：中序遍历，BST中序是递增序列
- **方法2**：递归验证，每个节点必须在范围内
- **范围传递**：左子树范围 `(min, node.val)`，右子树范围 `(node.val, max)`

**时间复杂度**：O(n) | **空间复杂度**：O(h)

---

### 94. 二叉树的中序遍历 ⭐⭐⭐
**核心思路**：递归、迭代、莫里斯遍历

**记忆模板**：
```python
# 方法1：递归
def inorderTraversal(root):
    result = []
    
    def inorder(node):
        if not node:
            return
        inorder(node.left)   # 左
        result.append(node.val)  # 根
        inorder(node.right)  # 右
    
    inorder(root)
    return result

# 方法2：迭代（栈）
def inorderTraversal(root):
    result = []
    stack = []
    curr = root
    
    while stack or curr:
        while curr:  # 一直向左
            stack.append(curr)
            curr = curr.left
        
        curr = stack.pop()
        result.append(curr.val)  # 访问根
        curr = curr.right  # 转向右子树
    
    return result
```

**关键点**：
- **递归**：左→根→右
- **迭代**：用栈模拟，一直向左，然后访问根，再转向右

**时间复杂度**：O(n) | **空间复杂度**：O(h)

---

## 🧠 快速记忆口诀

1. **层序遍历**：队列+BFS，记录每层大小
2. **最近公共祖先**：递归查找，左右都有返回则当前是LCA
3. **构造二叉树**：前序确定根，中序确定范围
4. **最大路径和**：后序遍历，返回单边贡献，全局记录最大路径
5. **验证BST**：中序递增，或递归验证范围

---

## 💡 二叉树常用技巧

### 1. 递归模板
```python
# 模板：递归处理
def dfs(node):
    if not node:
        return 基础值
    
    left = dfs(node.left)
    right = dfs(node.right)
    
    # 处理当前节点
    return 结果
```

### 2. BFS模板
```python
# 模板：层序遍历
queue = deque([root])
while queue:
    level_size = len(queue)
    for _ in range(level_size):
        node = queue.popleft()
        # 处理节点
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
```

### 3. 前中后序遍历
```python
# 前序：根→左→右
# 中序：左→根→右
# 后序：左→右→根
```

---

## 📝 其他题目快速参考

- **104. 最大深度**：递归 `max(left, right) + 1`
- **226. 翻转二叉树**：递归交换左右子树
- **101. 对称二叉树**：递归比较左右子树
- **543. 直径**：后序遍历，返回高度，全局记录直径
- **199. 右视图**：BFS每层最后一个
- **114. 展开为链表**：后序遍历，右左根
- **108. 有序数组转BST**：递归构建，中点作为根
- **230. 第K小元素**：中序遍历，第K个
- **437. 路径总和III**：前缀和+哈希，双递归

---

## 📝 刷题检查清单

- [ ] 层序遍历：能快速写出BFS代码
- [ ] 最近公共祖先：能想到递归查找，左右都有返回
- [ ] 构造二叉树：能想到前序确定根，中序确定范围
- [ ] 最大路径和：能想到后序遍历，单边贡献
- [ ] 验证BST：能想到中序递增或递归验证范围

---

## 🎓 总结

**二叉树 = 递归 + BFS + DFS**
- 递归：构造、验证、路径问题
- BFS：层序遍历
- DFS：前中后序遍历

**核心模式**：
1. 递归（最近公共祖先、构造二叉树）
2. BFS（层序遍历）
3. 后序遍历（最大路径和、直径）
4. 中序遍历（验证BST、第K小）
