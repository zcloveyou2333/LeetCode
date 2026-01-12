# 09_图论 - 快速掌握

## 🎯 图论核心思想
**一句话总结**：DFS、BFS、拓扑排序、Trie树，图的遍历和搜索

**使用场景**：
- DFS/BFS：岛屿、连通性
- 拓扑排序：课程表、依赖关系
- Trie树：前缀匹配、字符串搜索

---

## 📚 题目快速讲解

### 200. 岛屿数量 ⭐⭐⭐⭐⭐
**核心思路**：DFS/BFS标记访问，四个方向遍历

**记忆模板**：
```python
def numIslands(grid):
    if not grid:
        return 0
    
    m, n = len(grid), len(grid[0])
    count = 0
    
    def dfs(i, j):
        if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != '1':
            return
        
        grid[i][j] = '0'  # 标记为已访问
        
        # 四个方向
        dfs(i+1, j)
        dfs(i-1, j)
        dfs(i, j+1)
        dfs(i, j-1)
    
    for i in range(m):
        for j in range(n):
            if grid[i][j] == '1':
                dfs(i, j)
                count += 1
    
    return count
```

**关键点**：
- **DFS标记**：访问过的标记为'0'
- **四个方向**：上下左右
- **边界检查**：检查索引是否越界
- **计数**：每次DFS找到一个岛屿

**时间复杂度**：O(m*n) | **空间复杂度**：O(m*n) 递归栈

---

### 994. 腐烂的橘子 ⭐⭐⭐⭐
**核心思路**：多源BFS，队列初始加入所有腐烂橘子

**记忆模板**：
```python
from collections import deque

def orangesRotting(grid):
    m, n = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    
    # 多源BFS：初始加入所有腐烂橘子
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 2:
                queue.append((i, j, 0))  # (行, 列, 时间)
            elif grid[i][j] == 1:
                fresh += 1
    
    if fresh == 0:
        return 0
    
    directions = [(0,1), (0,-1), (1,0), (-1,0)]
    max_time = 0
    
    while queue:
        i, j, time = queue.popleft()
        
        for di, dj in directions:
            ni, nj = i + di, j + dj
            if 0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1:
                grid[ni][nj] = 2
                fresh -= 1
                max_time = max(max_time, time + 1)
                queue.append((ni, nj, time + 1))
    
    return max_time if fresh == 0 else -1
```

**关键点**：
- **多源BFS**：队列初始加入所有腐烂橘子
- **记录时间**：每个节点记录时间
- **统计新鲜橘子**：初始统计，腐烂时减1
- **判断完成**：新鲜橘子为0时完成

**时间复杂度**：O(m*n) | **空间复杂度**：O(m*n)

---

### 207. 课程表 ⭐⭐⭐⭐⭐
**核心思路**：拓扑排序，计算入度，BFS处理

**记忆模板**：
```python
from collections import deque, defaultdict

def canFinish(numCourses, prerequisites):
    # 构建图：邻接表
    graph = defaultdict(list)
    indegree = [0] * numCourses
    
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] += 1
    
    # BFS：从入度为0的节点开始
    queue = deque([i for i in range(numCourses) if indegree[i] == 0])
    count = 0
    
    while queue:
        course = queue.popleft()
        count += 1
        
        for next_course in graph[course]:
            indegree[next_course] -= 1
            if indegree[next_course] == 0:
                queue.append(next_course)
    
    return count == numCourses
```

**关键点**：
- **构建图**：邻接表存储依赖关系
- **计算入度**：每个节点的入度
- **BFS处理**：从入度为0的节点开始
- **判断有环**：如果处理的节点数 < 总节点数，说明有环

**时间复杂度**：O(V+E) | **空间复杂度**：O(V+E)

---

### 208. 实现Trie前缀树 ⭐⭐⭐⭐⭐
**核心思路**：每个节点有26个子节点，isEnd标记单词结束

**记忆模板**：
```python
class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        node = self.root
        for char in word:
            idx = ord(char) - ord('a')
            if not node.children[idx]:
                node.children[idx] = TrieNode()
            node = node.children[idx]
        node.isEnd = True
    
    def search(self, word):
        node = self._find(word)
        return node is not None and node.isEnd
    
    def startsWith(self, prefix):
        return self._find(prefix) is not None
    
    def _find(self, prefix):
        node = self.root
        for char in prefix:
            idx = ord(char) - ord('a')
            if not node.children[idx]:
                return None
            node = node.children[idx]
        return node
```

**关键点**：
- **节点结构**：26个子节点（26个字母），isEnd标记
- **插入**：遍历字符，创建路径，最后标记isEnd
- **查找**：遍历字符，找到节点且isEnd为True
- **前缀匹配**：找到节点即可，不需要isEnd

**时间复杂度**：O(m)，m是单词长度 | **空间复杂度**：O(ALPHABET_SIZE * N * M)

---

## 🧠 快速记忆口诀

1. **岛屿数量**：DFS标记访问，四个方向
2. **腐烂橘子**：多源BFS，队列初始加入所有源
3. **课程表**：拓扑排序，计算入度，BFS处理
4. **Trie树**：26个子节点，isEnd标记单词结束

---

## 💡 图论常用技巧

### 1. DFS模板
```python
# 模板：DFS标记访问
def dfs(i, j):
    if 边界检查 or 已访问:
        return
    
    标记为已访问
    
    # 四个方向
    for di, dj in directions:
        dfs(i+di, j+dj)
```

### 2. BFS模板
```python
# 模板：BFS遍历
queue = deque([起点])
visited = set([起点])

while queue:
    node = queue.popleft()
    # 处理节点
    
    for next_node in 相邻节点:
        if next_node not in visited:
            visited.add(next_node)
            queue.append(next_node)
```

### 3. 拓扑排序模板
```python
# 模板：计算入度，BFS处理
indegree = [0] * n
graph = 构建图

queue = deque([入度为0的节点])
while queue:
    node = queue.popleft()
    for next_node in graph[node]:
        indegree[next_node] -= 1
        if indegree[next_node] == 0:
            queue.append(next_node)
```

---

## 📝 刷题检查清单

- [ ] 岛屿数量：能快速写出DFS标记访问代码
- [ ] 腐烂橘子：能想到多源BFS
- [ ] 课程表：能想到拓扑排序，计算入度
- [ ] Trie树：能想到26个子节点，isEnd标记

---

## 🎓 总结

**图论 = DFS + BFS + 拓扑排序 + Trie树**
- DFS：岛屿、连通性
- BFS：多源BFS、层序遍历
- 拓扑排序：依赖关系、有向图判环
- Trie树：前缀匹配

**四种模式**：
1. DFS标记（岛屿数量）
2. 多源BFS（腐烂橘子）
3. 拓扑排序（课程表）
4. Trie树（前缀树）
